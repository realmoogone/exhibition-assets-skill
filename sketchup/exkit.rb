# ExKit for SketchUp. In the Ruby Console:
#   load 'C:/path/to/exhibition-design-assets/sketchup/exkit.rb'
#   ExKit.insert('sofa-modular', seats: 3)
#   ExKit.update(seats: 4)            # changes the selected component in place
#   ExKit.params                      # current values of the selected component
#   ExKit.insert_file('D:/models/chair.skp')   # any SKP of your own, see: python -m exkit local
require 'json'
require 'open3'
require 'sketchup'
module ExKit
  ROOT = File.expand_path('..', __dir__.to_s) unless const_defined?(:ROOT)
  class << self
    def scene(id, params)
      py = ENV['EXKIT_PYTHON'] || (Sketchup.platform == :platform_win ? 'python' : 'python3')
      out = File.join(Sketchup.temp_dir, "exkit_#{Process.pid}")
      msg, st = Open3.capture2e(py, '-m', 'exkit', 'build', id.to_s, '--params-json', JSON.generate(params), '-f', 'json', '-o', out, '-n', 'scene', chdir: ROOT)
      raise msg.dup.force_encoding('UTF-8') unless st.success?
      JSON.parse(File.read(File.join(out, 'scene.json'), encoding: 'UTF-8'))
    end

    def insert(id, at: [0, 0, 0], rot: 0, **params)
      insert_scene(scene(id, params), at: at, rot: rot)
    end

    def insert_scene(data, at: [0, 0, 0], rot: 0)
      operation('ExKit insert') do |model|
        d = model.definitions.add(data['id'])
        fill(model, d, data)
        t = Geom::Transformation.new(Geom::Point3d.new(*at.map { |c| c.to_f.mm })) * Geom::Transformation.rotation(ORIGIN, Z_AXIS, rot.degrees)
        model.active_entities.add_instance(d, t)
      end
    end

    # Place one of your own SKP files. Found with: python -m exkit local search
    def insert_file(path, at: [0, 0, 0], rot: 0)
      raise "File not found: #{path}" unless File.exist?(path)
      operation('ExKit insert file') do |model|
        d = model.definitions.load(path, allow_newer: true)
        t = Geom::Transformation.new(Geom::Point3d.new(*at.map { |c| c.to_f.mm })) * Geom::Transformation.rotation(ORIGIN, Z_AXIS, rot.degrees)
        model.active_entities.add_instance(d, t)
      end
    end

    # Rebuild the selected component with new values. Position is kept.
    def update(instance = nil, **params)
      i = instance || selected
      old = JSON.parse(i.definition.get_attribute('exkit', 'params'))
      data = scene(i.definition.get_attribute('exkit', 'id'), old.merge(params.map { |k, v| [k.to_s, v] }.to_h))
      operation('ExKit update') do |model|
        i.make_unique if i.definition.instances.length > 1
        i.definition.entities.clear!
        fill(model, i.definition, data)
        i
      end
    end

    def params(instance = nil)
      JSON.parse((instance || selected).definition.get_attribute('exkit', 'params'))
    end

    private

    def selected
      i = Sketchup.active_model.selection.find { |e| e.is_a?(Sketchup::ComponentInstance) && e.definition.get_attribute('exkit', 'id') }
      i || raise('Select an ExKit component first')
    end

    def operation(name)
      model = Sketchup.active_model
      model.start_operation(name, true)
      r = yield model
      model.commit_operation
      r
    rescue StandardError
      model.abort_operation
      raise
    end

    def material(model, name, rgba)
      key = "ex_#{name.delete('#')}"
      model.materials[key] || model.materials.add(key).tap do |m|
        m.color = Sketchup::Color.new(*rgba[0, 3].map(&:to_i))
        m.alpha = rgba[3].to_f
      end
    end

    def fill(model, definition, data)
      groups = {}
      data['parts'].each do |p|
        *dir, leaf = p['name'].split('/')
        parent = definition.entities
        parent = (groups[dir[0]] ||= parent.add_group.tap { |x| x.name = dir[0] }).entities unless dir.empty?
        g = parent.add_group
        g.name = leaf
        mesh(g.entities, p, material(model, p['material'], data['materials'][p['material']]))
      end
      definition.set_attribute('exkit', 'id', data['id'])
      definition.set_attribute('exkit', 'params', JSON.generate(data['params']))
    end

    def mesh(ents, part, mat)
      pts = part['vertices'].map { |v| Geom::Point3d.new(*v.map { |c| c.to_f.mm }) }
      if ents.respond_to?(:build)
        ents.build do |b|
          part['faces'].each { |f| paint(b.add_face(f[0].map { |i| pts[i] }, holes: f[1..-1].map { |h| h.map { |i| pts[i] } }), mat) }
        end
      else
        part['faces'].each do |f|
          face = ents.add_face(f[0].map { |i| pts[i] })
          f[1..-1].each { |h| ents.add_face(h.map { |i| pts[i] }).erase! }
          face.reverse! if face.valid? && face.normal.dot(normal(f[0].map { |i| pts[i] })) < 0
          paint(face, mat)
        end
      end
      ents.grep(Sketchup::Edge).each do |e|
        next unless e.faces.length == 2 && e.faces[0].normal.angle_between(e.faces[1].normal) < 41.degrees
        e.soft = e.smooth = true
      end
    end

    def paint(face, mat)
      face.material = face.back_material = mat if face
    end

    def normal(pts)
      v = Geom::Vector3d.new(0, 0, 0)
      pts.each_with_index { |a, i| v += (a - pts[0]) * (pts[(i + 1) % pts.length] - pts[0]) if i > 0 }
      v
    end
  end
end

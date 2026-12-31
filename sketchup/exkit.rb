# ExKit for SketchUp. In the Ruby Console:
#   load 'C:/path/to/exhibition-assets-skill/sketchup/exkit.rb'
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
        old = parts_of(i.definition)
        i.definition.entities.clear!
        old.each { |d| model.definitions.remove(d) if d.instances.empty? } if model.definitions.respond_to?(:remove)
        fill(model, i.definition, data)
        i
      end
    end

    def params(instance = nil)
      JSON.parse((instance || selected).definition.get_attribute('exkit', 'params'))
    end

    private

    def parts_of(definition)
      inside = definition.entities.grep(Sketchup::Group).flat_map { |g| g.entities.to_a } + definition.entities.to_a
      inside.grep(Sketchup::ComponentInstance).map(&:definition).uniq.select { |d| d.get_attribute('exkit', 'mesh') }
    end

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

    def material(model, name, rgba, tex = nil)
      key = "ex_#{name.delete('#@')}"
      model.materials[key] || model.materials.add(key).tap do |m|
        m.color = Sketchup::Color.new(*rgba[0, 3].map(&:to_i))
        m.alpha = rgba[3].to_f
        file = tex && [tex['file'], File.join(ROOT, 'exkit', tex['file'].tr('\\', '/').split('/').last(2).join('/'))].find { |f| File.exist?(f) }
        m.texture = [file, tex['mm'][0].to_f.mm, tex['mm'][1].to_f.mm] if file
      end
    end

    def fill(model, definition, data)
      groups = {}
      defs = data['meshes'].map do |s|
        d = model.definitions.add("#{data['id']}/part")
        d.set_attribute('exkit', 'mesh', data['id'])
        mesh(d.entities, s, material(model, s['material'], data['materials'][s['material']], (data['textures'] || {})[s['material']]))
        d
      end
      data['parts'].each do |p|
        *dir, leaf = p['name'].split('/')
        parent = definition.entities
        parent = (groups[dir[0]] ||= parent.add_group.tap { |x| x.name = dir[0] }).entities unless dir.empty?
        a = p['matrix']
        t = Geom::Transformation.new([0, 1, 2].flat_map { |j| [a[0][j], a[1][j], a[2][j], 0.0] } + a.map { |r| r[3].to_f.mm.to_f } + [1.0])
        parent.add_instance(defs[p['mesh']], t).name = leaf
      end
      definition.set_attribute('exkit', 'id', data['id'])
      definition.set_attribute('exkit', 'params', JSON.generate(data['params']))
    end

    def mesh(ents, part, mat)
      pts = part['vertices'].map { |v| Geom::Point3d.new(*v.map { |c| c.to_f.mm }) }
      hide = (part['hide'] || []).map { |a, b| [key(pts[a]), key(pts[b])].sort }.to_h { |e| [e, true] }
      add = lambda do |f, uv, face|
        outer = f[0].map { |i| pts[i] }
        face.reverse! if face && face.valid? && face.normal.dot(normal(outer)) < 0
        paint(face, mat, outer, uv && uv[0])
      end
      if ents.respond_to?(:build)
        ents.build do |b|
          part['faces'].each_with_index { |f, k| add.call(f, part['uv'] && part['uv'][k], b.add_face(f[0].map { |i| pts[i] }, holes: f[1..-1].map { |h| h.map { |i| pts[i] } })) }
        end
      else
        part['faces'].each_with_index do |f, k|
          face = ents.add_face(f[0].map { |i| pts[i] })
          f[1..-1].each { |h| ents.add_face(h.map { |i| pts[i] }).erase! }
          add.call(f, part['uv'] && part['uv'][k], face)
        end
      end
      ents.grep(Sketchup::Edge).each do |e|
        if e.faces.length < 2
          e.hidden = true if hide[[key(e.start.position), key(e.end.position)].sort]
          next
        end
        smooth = e.faces[0].normal.angle_between(e.faces[1].normal) < 41.degrees
        e.smooth = true if smooth
        e.soft = true if smooth || hide[[key(e.start.position), key(e.end.position)].sort]
      end
    end

    def key(p)
      p.to_a.map { |c| (c.to_f * 200).round }
    end

    # Three corners far apart fix the texture on the face.
    def paint(face, mat, pts, uv)
      return unless face
      face.material = face.back_material = mat
      return unless uv && mat.texture
      a = (1...pts.length).max_by { |i| pts[i].distance(pts[0]) }
      b = ((1...pts.length).to_a - [a]).max_by { |i| ((pts[i] - pts[0]) * (pts[a] - pts[0])).length }
      list = [0, a, b].flat_map { |i| [pts[i], Geom::Point3d.new(uv[i][0], uv[i][1], 1)] }
      face.position_material(mat, list, true)
      face.position_material(mat, list, false)
    rescue ArgumentError
      nil
    end

    def normal(pts)
      v = Geom::Vector3d.new(0, 0, 0)
      pts.each_with_index { |a, i| v += (a - pts[0]) * (pts[(i + 1) % pts.length] - pts[0]) if i > 0 }
      v
    end
  end
end

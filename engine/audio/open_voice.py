"""Opens up the free Kokoro model (Apache-2.0) so a performance can be directed. The published file takes one speed for a whole passage. This writes two copies:
  OUT.onnx       speed is one value per sound, f0_mul multiplies the planned pitch and en_add changes the planned loudness, both per half frame (12.5 ms); the plan itself comes back out
  OUT.plan.onnx  only the part that plans (lengths, pitch, loudness), 90 MB instead of 325 and several times quicker, so a line can be planned, corrected and planned again before any sound is made
No weight is changed: it is the same voice. usage: open_voice.py model.onnx OUT.onnx
What V9 got wrong here, and why the voice sounded odd: the model reads its pitch curve in TWO places (as a hint for the sound, and as the vibration of the voice itself). V9 changed only the first, so every stressed word was given two different pitches at once. Both are tapped now, and so is the loudness curve."""
import sys, onnx
from onnx import helper as h, TensorProto as T
m = onnx.load(sys.argv[1]); g = m.graph; sp = next(i for i in g.input if i.name == 'speed').type.tensor_type.shape.dim[0]; sp.Clear(); sp.dim_param = 'speeds'
def tap(unsqueeze, op, inp, out):   # every place that reads the planned curve now reads the directed one
    src = next(n for n in g.node if n.output[0] == unsqueeze).input[0]; use = [(n, k) for n in g.node for k, i in enumerate(n.input) if i == src]; first = min(next(i for i, n in enumerate(g.node) if n.name == q.name) for q, _ in use)
    for n, k in use: n.input[k] = out
    g.node.insert(first, h.make_node(op, [src, inp], [out], name='/direct/' + op)); g.input.append(h.make_tensor_value_info(inp, T.FLOAT, [1, 'halfframes'])); g.output.append(h.make_tensor_value_info(src, T.FLOAT, None)); print(f'{inp:7} {src} was read by', [n.name for n, _ in use]); return src
pitch, loud = tap('/decoder/Unsqueeze_output_0', 'Mul', 'f0_mul', 'f0_directed'), tap('/decoder/Unsqueeze_1_output_0', 'Add', 'en_add', 'en_directed'); g.output.append(h.make_tensor_value_info('/ReduceSum_output_0', T.FLOAT, None)); onnx.save(m, sys.argv[2])
want = [pitch, loud, next(o.name for o in g.output if o.name not in ('audio', pitch, loud, '/ReduceSum_output_0')), '/ReduceSum_output_0']   # pitch, loudness, whole frames per sound, and the lengths before rounding
def needs(n):   # everything a node reads, the insides of its loops and branches included
    r = set(n.input)
    for a in n.attribute:
        for sub in ([a.g] if a.HasField('g') else []) + list(a.graphs):
            for q in sub.node: r |= needs(q)
            r |= {o.name for o in sub.output}
    return r
prod = {o: i for i, n in enumerate(g.node) for o in n.output}; keep, todo = set(), list(want)
while todo:
    i = prod.get(todo.pop())
    if i is not None and i not in keep: keep.add(i); todo += needs(g.node[i])
N = [g.node[i] for i in sorted(keep)]; used = set().union(*[needs(n) for n in N]); q = h.make_graph(N, 'planner', [i for i in g.input if i.name in ('tokens', 'style', 'speed')], [o for n in want for o in g.output if o.name == n], [i for i in g.initializer if i.name in used])
p = h.make_model(q, opset_imports=m.opset_import, ir_version=m.ir_version, functions=m.functions); p.metadata_props.extend(m.metadata_props); onnx.save(p, sys.argv[2].replace('.onnx', '.plan.onnx')); print(len(N), 'of', len(g.node), 'steps are planning:', want)

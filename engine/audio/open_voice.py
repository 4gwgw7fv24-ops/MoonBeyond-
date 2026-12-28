"""Opens up the free Kokoro model (Apache-2.0) so a performance can be directed. The published file takes one speed for a whole passage. This writes a copy in which
  speed    is one value per sound, so a single word can be lingered on and the small words around it can be quick
  f0_mul   multiplies the pitch the model planned, per half frame (12.5 ms), so a word can be lifted or a question can rise
  f0, dur, raw  (pitch, whole frames, and the length before rounding) come back out, so the plan can be read, corrected and run again
No weight is changed: it is the same voice. usage: open_voice.py model.onnx out.onnx"""
import sys, onnx
from onnx import helper as h, TensorProto as T
m = onnx.load(sys.argv[1]); g = m.graph; sp = next(i for i in g.input if i.name == 'speed').type.tensor_type.shape.dim[0]; sp.Clear(); sp.dim_param = 'speeds'
i = next(k for k, n in enumerate(g.node) if n.output[0] == '/decoder/Unsqueeze_output_0'); f0 = g.node[i].input[0]; g.node[i].input[0] = 'f0_directed'
g.node.insert(i, h.make_node('Mul', [f0, 'f0_mul'], ['f0_directed'], name='/direct/Mul')); g.input.append(h.make_tensor_value_info('f0_mul', T.FLOAT, [1, 'halfframes'])); g.output.append(h.make_tensor_value_info(f0, T.FLOAT, None)); g.output.append(h.make_tensor_value_info('/ReduceSum_output_0', T.FLOAT, None)); onnx.save(m, sys.argv[2]); print('pitch tensor:', f0)

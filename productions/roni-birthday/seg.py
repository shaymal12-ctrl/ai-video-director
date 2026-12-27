import cv2,numpy as np,onnxruntime as ort,sys
o=ort.SessionOptions();o.intra_op_num_threads=1;s=ort.InferenceSession('../seg/h.onnx',o,providers=['CPUExecutionProvider']);n=s.get_inputs()[0].name;a,b=map(int,sys.argv[1:])
for i in range(a,b):
    im=cv2.imread(f'f/{i:04d}.png');x=cv2.resize(im,(1024,1024))[...,::-1].astype(np.float32)/255-.5;y=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];y=(y-y.min())/(y.max()-y.min());cv2.imwrite(f'pm/{i:04d}.png',(cv2.resize(y,(720,1280),interpolation=cv2.INTER_LINEAR)*255).astype(np.uint8))

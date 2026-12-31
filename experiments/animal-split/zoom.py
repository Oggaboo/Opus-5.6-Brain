import sys; n,*T=sys.argv[1:]; sys.argv=['a',n,'stills']; import cv2,numpy as np
src=open('animals.py').read().split("if mode=='stills'")[0]; exec(src); g=np.zeros((960,1080,3),np.float32); cv2.imwrite(f'build/{n}/z.jpg',np.hstack([comp(float(t),g)[900:] for t in T]))

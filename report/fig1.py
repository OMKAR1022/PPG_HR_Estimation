import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig,ax=plt.subplots(figsize=(7.4,2.9),dpi=200); ax.set_xlim(0,100); ax.set_ylim(0,40); ax.axis('off')
B="#dbe9f7";BE="#2b6cb0";O="#fde5cc";OE="#c05621";G="#eeeeee";GE="#555555"
def box(x,y,w,h,t,fc,ec,fs=7.2,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.3,rounding_size=1.2",fc=fc,ec=ec,lw=1.2))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,fontweight='bold' if bold else 'normal')
def arr(x1,y1,x2,y2,c="#333",ls='-'):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=9,lw=1.1,color=c,linestyle=ls))
ax.add_patch(FancyBboxPatch((17.5,3),47,34,boxstyle="round,pad=0.3,rounding_size=1.5",fc="none",ec=BE,lw=1,ls='--'))
ax.text(41,34.6,"AIM 1: motion-aware front end",ha='center',fontsize=7.4,color=BE,fontweight='bold')
ax.add_patch(FancyBboxPatch((67,3),31.5,34,boxstyle="round,pad=0.3,rounding_size=1.5",fc="none",ec=OE,lw=1,ls='--'))
ax.text(82.7,34.6,"AIM 2: learned back end",ha='center',fontsize=7.4,color=OE,fontweight='bold')
box(0.5,22,14.5,10,"Wrist PPG\n(green LED)",G,GE); box(0.5,8,14.5,10,"3-axis\naccelerometer",G,GE)
box(19.5,14,12.5,12,"FIR band-pass\n0.7–4 Hz\n(zero phase)",B,BE)
box(35,22,27,9,"Adaptive filter bank\nLMS | NLMS | RLS",B,BE)
box(35,6.5,27,13,"Noise references\nx, y, z, |a|, successive\n(8 s window, 2 s step)",B,BE)
box(69,23,27,9,"FFT peak picking →\ncandidate HRs (6 per window)",B,BE,fs=6.8)
box(69,9,27,11.5,"Sequence model (CNN+BiGRU)\nselect / fuse candidates\n→ HR + confidence",O,OE,fs=6.8)
arr(15,27,19.5,22); arr(15,13,19.5,18); arr(32,21,35,26.5); arr(32,19,35,14); arr(48.5,19.5,48.5,22)
arr(62,26.5,69,27.5); arr(82.5,23,82.5,20.5)
ax.text(82.5,5.6,"Output: HR (BPM) + uncertainty",ha='center',fontsize=6.8,fontweight='bold')
ax.text(8,3.4,"Rest, walk, run (TROIKA),\n8 daily activities (PPG-DaLiA)",ha='center',fontsize=6,color=GE)
ax.text(82.5,-0.2,"Trained on ECG-derived BPM labels",ha='center',fontsize=6.2,color=OE)
fig.savefig("fig1.png",bbox_inches='tight',pad_inches=0.05)

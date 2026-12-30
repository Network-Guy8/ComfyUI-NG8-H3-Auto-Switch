"""NG8 H3 music controls. Uses the installed ComfyUI audio loader."""
import os

import re,sys
def pick_duration(prompt,seconds):
    import nodes
    cls=nodes.NODE_CLASS_MAPPINGS.get('NG8OpenWebUI')
    resolver=getattr(sys.modules.get(getattr(cls,'__module__','')), 'resolve_duration', None)
    if resolver:
        value,source=resolver(prompt,None)
        if source in ('prompt','timeline'):
            return float(value),source
    unit=r'(\d+(?:\.\d+)?)\s*[-–—]?\s*(?:s|secs?|seconds?)\b'
    totals=set()
    for expr in (r'\b(?:duration|runtime|video length|clip length)\s*(?:is|of|[:=])?\s*'+unit,
                 r'(?<![\w.])'+unit+r'\s+(?:(?:cinematic|continuous|single|long|dance|music)\s+)*(?:video|clip|shot|animation|sequence)\b',
                 r'^\s*'+unit+r'\s*[.!]?\s*$'):
        totals.update(float(v) for v in re.findall(expr,prompt,re.I|re.M))
    if len(totals)>1: raise ValueError('Conflicting durations. Keep one Duration line.')
    if totals: return totals.pop(),'prompt'
    times=[float(t) for t in re.findall(r'^\s*(\d+(?:\.\d+)?)\s*s\s*:',prompt,re.M|re.I)]
    if len(times)>1 and times[0]==0 and all(b>a for a,b in zip(times,times[1:])):
        return times[-1],'last cue'
    return float(seconds),'Seconds fallback'

class Music:
    @classmethod
    def INPUT_TYPES(cls):
        import folder_paths
        root = folder_paths.get_input_directory()
        files = sorted(f for f in os.listdir(root) if f.lower().endswith(
            ('.wav','.flac','.mp3','.ogg','.m4a','.aac','.opus','.mp4','.webm')))
        return {'required':{'mode':('NG8_MUSIC_MODE',),
            'track':(['(select track)']+files,),
            'seconds':('FLOAT',{'forceInput':True}),
            'prompt':('STRING',{'forceInput':True}), 'use_full_track':('BOOLEAN',{'default':False}), 'start_seconds':('FLOAT',{'default':0.,'min':0.,'max':86400.,'step':0.01})}}
    RETURN_TYPES=('NG8_MUSIC_MODE','AUDIO','FLOAT')
    RETURN_NAMES=('mode','soundtrack','duration')
    FUNCTION='run'
    CATEGORY='NG8/H3'
    @classmethod
    def IS_CHANGED(cls,mode,track,**kw):
        import folder_paths
        if mode=='Disabled' or track=='(select track)': return 0
        return os.stat(folder_paths.get_annotated_filepath(track)).st_mtime_ns
    def run(self,mode,track,seconds,use_full_track,prompt,start_seconds=0.):
        seconds,source=pick_duration(prompt,seconds)
        if seconds<=0: raise ValueError('Duration must be positive.')
        explicit=source!='Seconds fallback'
        if mode=='Disabled' or explicit or not use_full_track:
            print(f'[NG8 Duration] {seconds:g}s via {source}')
        else:
            print('[NG8 Duration] remaining soundtrack')
        if mode=='Disabled': return mode,None,seconds
        if track=='(select track)': raise ValueError('Select a track in NG8 Music first.')
        import nodes
        loader=nodes.NODE_CLASS_MAPPINGS['LoadAudio']
        result=getattr(loader(),loader.FUNCTION)(audio=track)
        audio=(result.args if hasattr(result,'args') else result)[0]
        sr=audio['sample_rate']
        wave=audio['waveform']
        start=round(start_seconds*sr)
        if start>=wave.shape[-1]: raise ValueError('Start offset exceeds track length. Lower start_seconds.')
        wave=wave[...,start:]
        if explicit and round(seconds*sr)>wave.shape[-1]:
            available = wave.shape[-1] / sr
            if seconds - available <= 0.5:
                print(f'[NG8 Audio] Auto-trim: {seconds:.3f}s -> {available:.3f}s')
                seconds = available
            else:
                raise ValueError(f'Need {seconds:g}s, only {available:.3f}s remain. Lower the offset or shorten the prompt.')
        size=wave.shape[-1] if use_full_track and not explicit else min(wave.shape[-1],round(seconds*sr))
        if size<=0: raise ValueError('Choose a non-empty audio segment.')
        print(f'[NG8 H3 Music] {mode} | {start/sr:.3f} to {(start+size)/sr:.3f} seconds')
        return mode,dict(audio,waveform=wave[...,:size].contiguous()),size/sr

class AudioChoice:
    CATEGORY='NG8/H3'
    FUNCTION='run'
    RETURN_TYPES=('AUDIO',)
    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{'mode':('NG8_MUSIC_MODE',{'forceInput':True}),
            'track':('AUDIO',{'lazy':True}),'alternate':('AUDIO',{'lazy':True}),
            'purpose':(['Guide','Export'],)}}
    def selected(self,mode,purpose):
        return 'alternate' if mode==('Beats' if purpose=='Guide' else 'Disabled') else 'track'
    def check_lazy_status(self,mode,purpose,**kw):
        key=self.selected(mode,purpose)
        return [key] if kw.get(key) is None else []
    def run(self,mode,purpose,**kw):
        return (kw[self.selected(mode,purpose)],)

class SampleChoice:
    CATEGORY='NG8/H3'
    FUNCTION='run'
    RETURN_TYPES=('MODEL','LATENT')
    @classmethod
    def INPUT_TYPES(cls):
        return {'required':dict(cfg_model=('MODEL',{'lazy':True}),mode=('NG8_MUSIC_MODE',{'forceInput':True}),**{
            p+k:(k.upper(),{'lazy':True}) for p in ('plain_','guided_') for k in ('model','latent')})}
    def keys(self,mode):
        if mode=='Audio CFG': return ['cfg_model','guided_latent']
        prefix='plain_' if mode=='Disabled' else 'guided_'
        return [prefix+'model',prefix+'latent']
    def check_lazy_status(self,mode,**kw):
        return [k for k in self.keys(mode) if kw.get(k) is None]
    def run(self,mode,**kw):
        print('[NG8 H3 Music] Sampling:',mode,self.keys(mode))
        return tuple(kw[k] for k in self.keys(mode))

NODE_CLASS_MAPPINGS={'NG8H3MusicControl':Music,'NG8H3MusicAudio':AudioChoice,'NG8H3MusicSample':SampleChoice}



class MusicOff:
    CATEGORY='NG8/H3'
    RETURN_TYPES=('NG8_MUSIC_MODE',)
    FUNCTION='run'
    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{}}
    def run(self):
        return ('Disabled',)

class MusicGate:
    CATEGORY='NG8/H3'
    RETURN_TYPES=('NG8_MUSIC_MODE',)
    FUNCTION='run'
    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{'fallback':('NG8_MUSIC_MODE',),'method':(['Beats','Music','Audio CFG'],)}}
    def run(self,fallback,method):
        return (method,)

NODE_CLASS_MAPPINGS.update(NG8H3MusicOff=MusicOff, NG8H3MusicGate=MusicGate)

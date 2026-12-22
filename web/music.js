import { app } from "../../scripts/app.js";
import { api } from "../../scripts/api.js";
app.registerExtension({
 name:"NG8.H3.Music",
 async beforeRegisterNodeDef(type,def){
  if(def.name!=="NG8H3MusicControl")return;
  const original=type.prototype.onNodeCreated;
  type.prototype.onNodeCreated=function(...args){
   const result=original?.apply(this,args);
   const track=this.widgets?.find(w=>w.name==="track");
   if(!track)return result;
   const button=this.addWidget("button","Upload Music",null,()=>{
    const input=document.createElement("input");
    input.type="file";
    input.accept=".wav,.mp3,.flac,.ogg,.m4a,.aac,.opus,.mp4,.webm";
    input.onchange=async()=>{
     const file=input.files[0];
     if(!file)return;
     try{
      const form=new FormData();
      form.append("image",file);
      form.append("type","input");
      const response=await api.fetchApi("/upload/image",{method:"POST",body:form});
      if(!response.ok)throw Error("HTTP "+response.status);
      const {name,subfolder}=await response.json();
      if(!name||subfolder)throw Error("Expected a file in the ComfyUI input root.");
      const options=track.options.values;
      if(Array.isArray(options)&&!options.includes(name))options.push(name);
      track.value=name;
      track.callback?.(name);
      this.graph?.change();
      this.setDirtyCanvas(true,true);
     }catch(e){alert("NG8 upload: "+e.message)}
    };
    input.click();
   },{serialize:false});
   button.serialize=false;
   return result;
  };
 }
});

#### 1,问题：如何在多终端使用同样的配置，避免每次换了终端之后重新配置的繁琐和不便。 
--- 
#### 2,方案——同步配置源:  
<font size=8 color="purple">
1, 新建gist,获得token(具体步骤可参见网络资料)  


2, 本地插件配置好（特别是同步sync 插件） 


3, 将本地插件以及配置上传到git（第一次选择create and upload,后面upload即可）  


4, 其他终端ST3需要先安装sync插件（这里需要提供配置源的token和gist ID）  


5, 其他终端通过安装的sync插件选择Download下载即可。  
</font>
yum install git-core

源码安装nodejs

下载源码，tar -xvf nodejs_binary_file

环境配置，加到文件末尾即可(没有就新建)：vi /etc/profile

```vim .bash_profile

#往 .profile 新增环境变量
export NODE_HOME=/home/node-v14.4.0-linux-x64
export PATH=$PATH:$NODE_HOME/bin 
export NODE_PATH=$NODE_HOME/lib/node_modules

保存profile,
提交文件
source profile

检查是否安装成功
node -v

npm -v
```

 安装hexo

npm install -g hexo-cli



初始并建立文件夹hexo

hexo init  hexo



cd hexo,并安装依赖

npm install



创建博客coding100

hexo new 'coding100'



执行并生成网站

hexo generate



启动服务

hexo server



站点访问(默认4000端口)

http://IP:4000







```
menu:
  Index:
    url: /
    icon: fas fa-home
  Tags:
    url: /tags
    icon: fas fa-tags
  Categories:
    url: /categories
    icon: fas fa-bookmark
  Archives:
    url: /archives
    icon: fas fa-archive

```

更多配置参考网络资料与官网

https://github.com/blinkfox/hexo-theme-matery/blob/develop/README_CN.md





重新生成博客文件

hexo clean && hexo g

新建博客，

hexo new "title"

发布博客

hexo g -d

后面再继续完善。



new theme 3-hexo



最后配置了3-hexo

nginx直接转发静态文件，不需要proxy_pass:localhost:4000端口注释掉就可以了





添加评论系统

https://leancloud.cn/dashboard/app.html?appid=Gq6Db3Ktb6Wuw4SBdWfQGve7-gzGzoHsz#/key

name:devin2020

pwd:Synpo2014

appid:Gq6Db3Ktb6Wuw4SBdWfQGve7-gzGzoHsz

appkey:KiTD5JYfBWDTSdeYDPXl87SN

masterKey:sJMFk4yhjweSrkWDcCB6HSka



服务器IP地址：https://gq6db3kt.lc-cn-n1-shared.com

暂不支持放弃了

-------------------

来比力

https://was.livere.me/register?lang=zh-cn

user:917570905

pwd:synpo2014



太慢了,放弃



gitalk



ClientID:   c4c3ef9d4bebe6c47b7d

Client Secret: bfc9c04f87b837020fb8e90ab1d748cd22b75f3f

Devinwon

repo:Devinwon.github.io













- 博客园
- 简书
- 掘金
- segmanetFault

boostrap 可视化前端

v3.0:	http://www.ibootstrap.cn/#

v2.0:	https://www.bootcss.com/p/layoutit/
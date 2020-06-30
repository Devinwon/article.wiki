[toc]﻿
## docker的基本使用
### 0. 基本概念及关系  
- 迁移与部署：  
	- 打包--传送--运行  
	- 保证运行环境的一致性

- 基本关系  
	- （1个）镜像--（N个）容器--仓库（集中存放镜像（带标签）的场所）
	- 容器是镜像的实例
	- 镜像是容器的模板

### 1. docker的安装 
查看内核版本：`uname -r`   
yum更新 ：`yum update`  
docker安装：`curl -sSL https://get.docker.com/ | sh`  
查看docker版本：`docker -v`  
设置docker开机启动：`systemctl enable docker`  

### 2. docker的启动与停止  
- 启动docker服务：`service docker start`
- 停止docker服务：`service docker stop`
- 查看docker服务：`service docker status`

### 3. 镜像的操作  
- 搜索镜像  
	- 搜索镜像 `docker search image_name`  
	- 结果过滤  
		- `docker search --filter "is-official=true" image_name`  
		- `docker search --filter "is-automated=true" image_name`  
		- `docker search --filter stars=3 image_name`
	
- 拉取(下载)镜像  
	- `docker pull image_name`  
- 查看镜像  
	- `docker images`
- 删除镜像  
	- `docker rmi image_name`

### 4. 容器的操作  
- 创建容器
	- `docker run -itd --name=container_name image_name`
	- container_name  别名
	- image_name    镜像名 
- 查看容器（）
	- (运行中的) `docker ps`
	- (所有的 ) `docker ps -a`
- 启动、停止容器
	- 启动 `docker start container_name/container_id`
	- 停止 `docker stop container_name/container_id`
	- 重启 `docker restart container_name/container_id`
- 删除容器
	- 删除 `docker rm container_name/container_id`

	-
	-i  表示以交互模式运行容器
	-d  表示后台运行容器，并返回容器id
	-t  为容器新输入一个伪终端

- 进入(修改)容器：`docker exec -it container_name/container_id /bin/bash`
- 退出：`exit`
- 提交：`docker commit -a "author" -m "message" container_name/container_id`  
	- new_container_name : tag_name
	- 参数说明:
		- -a,可选参数，用于指定作者，
		- -m,可选，提交信息，说明你做了哪些修改
		- container_id,修改的容器ID
		- new_container_name,修改的容器名称,可自定义
		- tag_name,为镜像的标签，不写标签时默认为Latest.

### 5. 容器进阶操作
```
-------------------------------------------------
|		   --------------    宿主机  	|
|		   |	        |		|
80<-->80 容器      | 	    	|               |
|		   |            |       	|
|                   -------------       	|
|						|
-------------------------------------------------
```
- 端口映射： `docker run -itd --name=container_Name -p 宿主机端口：容器端口号`

- 文件挂载：`docker run -itd --name=container_Name -v /宿主机/文件目录/文件名：/容器/目录/文件名`
- 注意：挂载后，本地修改会同步（双向同步）到容器（常用在程序开发、数据备份中...）

- 容器的文件与本地相互复制(反过来一样)
`docker cp 容器名：/容器目录/文件名 /宿主机目录/文件名`


- 容器互联（容器间的交互）
`docker run -itd --link 要关联的容器名字：容器在被关联的容器中的别名`

- dockfile
- rm -rf ./*   删除当前目录下所有



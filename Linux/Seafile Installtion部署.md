'''
# @Author: Devin
# @Date: 2020-04-18 14:44:03
# @Last Modified by:   Devin
# @Last Modified time: 2020-04-18 14:44:03  
'''

### 运行环境
> CentOS 7

### seafile版本
> seafile 7.0.5(stable)

### 依赖环境
`yum install python python-setuptools MySQL-python python-urllib3 python-ldap -y`

### 安装步骤
1. 下载安装包
`wget http://seafile-downloads.oss-cn-shanghai.aliyuncs.com/seafile-server_7.0.5_x86-64.tar.gz`

2. 解压
`
tar -xvf seafile-server_7.0.5_x86-64.tar.gz
`

为了之后的操作与本文一致，请保证此时你的目录如下：
```
[root@MiWiFi-R1D-srv seafile]# pwd
/opt/seafile
[root@MiWiFi-R1D-srv seafile]# tree -L 2
.
├── installed
│   └── seafile-server_7.0.5_x86-64.tar.gz
└── seafile-server-7.0.5
    ├── check_init_admin.py
    ├── reset-admin.sh
    ├── runtime
    ├── seaf-fsck.sh
    ├── seaf-fuse.sh
    ├── seaf-gc.sh
    ├── seafile
    ├── seafile.sh
    ├── seahub
    ├── seahub.sh
    ├── setup-seafile-mysql.py
    ├── setup-seafile-mysql.sh
    ├── setup-seafile.sh
    ├── sql
    └── upgrade

7 directories, 11 files
```
> tips:跟seafile 相关的配置文件都可以放在 /opt/seafile/conf 目录下，便于集中管理.后续升级时,你只需要解压最新的安装包到 /opt/seafile 目录下.

3. 运行安装脚本,并根据提示进行操作
> ./setup-seafile-mysql.sh
    > What is the name of the server? It will be displayed on the client.
    > 3 - 15 letters or digits
    > [ server name ] SG_Disk
    >                          
    > What is the ip or domain of the server?
    > For example: www.mycompany.com, 192.168.1.101
    > [ This server's ip or domain ] 172.16.1.14
    >                          
    > Where do you want to put your seafile data?
    > Please use a volume with enough free space
    > [ default "/opt/seafile/seafile-data" ]
    >     
    > Which port do you want to use for the seafile fileserver?
    > [ default "8082" ]                     
    > 
    > -------------------------------------------------------
Please choose a way to initialize seafile databases:
-------------------------------------------------------

[1] Create new ccnet/seafile/seahub databases
[2] Use existing ccnet/seafile/seahub databases
    > 




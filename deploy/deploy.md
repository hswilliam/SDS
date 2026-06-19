# 项目部署

## 环境

1. 安装python3.11及对应包。
2. 安装IPFS服务，在管理员权限下运行`src/MR_IPFS/IPFS_install.py`即可；手动配置IPFS的可执行文件所在路径为环境变量，Windows默认在用户目录.ipfs_bin，Linux默认在目录/usr/local/bin。

## 运行

运行`src/main.py`便可通过回环地址`http://127.0.0.1:5000/`访问项目。

由于项目所需的Neo4j和AI服务接口已经在结题答辩后关闭，项目目前无法工作。

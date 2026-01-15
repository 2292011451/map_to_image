cd#!/usr/bin/env bash
#定义应用的组名
group_name='weather'
#定义应用名称
app_name='weather-py-pro'
#定义应用版本
app_version='5.0'
app_in_port='8181'
app_out_port='8182'
echo '----stop container----'
docker stop ${app_name}
echo '----rm container----'
docker rm ${app_name}
echo '----rm image----'
docker rmi docker.io/${app_name}:${app_version}
echo '----build image----'
docker build -t ${app_name}:${app_version} .
echo '----start container----'
docker run -d --restart=always \
-p ${app_out_port}:${app_in_port} \
-v /home/file/:/home/file/ \
--name ${app_name} docker.io/${app_name}:${app_version} \

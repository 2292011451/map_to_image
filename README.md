python 描点程序 支持传入点集合进行打点

pip install geopandas==0.14.1 -i https://pypi.tuna.tsinghua.edu.cn/simple

pip install pygeo -i https://pypi.tuna.tsinghua.edu.cn/simple

pip install gdal D:\project\company_project\weather\weather_draw\lib\GDAL-3.4.3-cp311-cp311-win_amd64.whl


docker run -d --restart=always \
-p 8081:8081 \
-v /home/config:/app/config \
-v /home/file:/home/file \
--name weather-python-pro docker.io/weather_python_pro:3.0 \
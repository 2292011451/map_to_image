# coding: utf-8
import configparser
import io
import os
from datetime import datetime

# 解决 fiona.path 兼容性问题
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

try:
    import fiona
    if not hasattr(fiona, 'path'):
        # 如果fiona没有path属性，则创建一个兼容模块
        import types
        fiona.path = types.ModuleType('fiona.path')
        # 添加可能需要的函数
        def _path_like(input_path):
            return input_path
        fiona.path.path_like = _path_like
except ImportError:
    pass

import geopandas as gpd
import matplotlib.pyplot as plt
from pydantic import BaseModel
from starlette.responses import StreamingResponse

config = configparser.ConfigParser()
config.read("./config/config.ini")
diskinfo = config['DISKINFO']
work_path = diskinfo["path"]
class PointForm(BaseModel):
    lon: float = None
    lat: float = None


class PointVo:
    def __init__(self, fileUrl):
        self.fileUrl = fileUrl

    def getFileUrl(self):
        return self.fileUrl




# 设置中文字体
plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 正确显示负号


def genPointToImgByCoun(lon, lat):
    shapefile_path = "./shp/coun/520100/guiyangAll.shp"

    data = gpd.read_file(shapefile_path, encoding="utf-8")

    # 地图标注
    fig, ax = plt.subplots(figsize=(10, 10))

    data.plot(ax=ax, edgecolor='black', facecolor='white')
    i = 1
    # Add annotations
    for x, y, label in zip(data.geometry.centroid.x, data.geometry.centroid.y, data['name']):
        print(label)
        labelnew = label.encode("gbk")
        # label = '%d' % (i)
        ax.annotate(label, xy=(x, y), xytext=(0, 0), textcoords="offset points", fontsize=6, color='black')
        i = i + 1

    for spine in plt.gca().spines.values():
        spine.set_visible(False)

    plt.xticks([])
    plt.yticks([])

    # Plot the points
    plt.scatter(lon, lat, color='red', label='热源点')

    now = datetime.now()

    year = now.strftime("%Y")
    month = now.strftime("%m")
    day = now.strftime("%d")

    fileParent = year + month + day + '/'

    filename = int(round(now.timestamp() * 1000))

    path = work_path + '/' +fileParent

    if not os.path.exists(path):
        os.makedirs(path)
        print("Folder created")
    else:
        print("Folder already exists")

    plt.show()
    file_path = path + str(filename) + '.png'

    plt.savefig(file_path, bbox_inches='tight', pad_inches=0.0, dpi=300)
    plt.close()

    # form = PointVo(file_path)
    # return form
    ile_like = open(file_path, mode="rb")
    return StreamingResponse(ile_like, media_type="image/jpg")


def genPointToImg(lon, lat, code,size):
    # 地图标注
    figure, ax = plt.subplots(figsize=(10, 10))
    shp_files = ["./shp/coun/" + code + "/" + code + ".shp", "./shp/coun/" + code + "/" + code + ".shp"]
    num = 0
    for shp_file in shp_files:
        data = gpd.read_file(shp_file, encoding="utf-8")
        if num == 0:
            data.plot(ax=ax, edgecolor='#C0E5F7', facecolor='white', linewidth=12)
            data.plot(ax=ax, edgecolor='black', facecolor='white', linewidth=3)
        else:
            data.plot(ax=ax, edgecolor='grey', facecolor='white', linewidth=1)
        num = num + 1

    # Add annotations
    for x, y, label in zip(data.geometry.centroid.x, data.geometry.centroid.y, data['name']):
        print(label)

        label, x, y = set_label(label, x, y)

        ax.annotate(label, xy=(x, y), xytext=(0, 0), textcoords="offset points", fontsize=10, color='black')

    for spine in plt.gca().spines.values():
        spine.set_visible(False)

    plt.xticks([])
    plt.yticks([])

    # Plot the points
    plt.scatter(lon, lat,s=size, color='red', label='热源点')

    now = datetime.now()

    year = now.strftime("%Y")
    month = now.strftime("%m")
    day = now.strftime("%d")

    fileParent = year + month + day + '/'

    filename = int(round(now.timestamp() * 1000))

    path = work_path +'/' +fileParent

    if not os.path.exists(path):
        os.makedirs(path)
        print("Folder created")
    else:
        print("Folder already exists")

    # plt.show()
    file_path = path + str(filename) + '.png'

    plt.savefig(file_path, bbox_inches='tight', pad_inches=0.0, dpi=300)
    plt.close()

    form = PointVo(file_path)
    return form
    # ile_like = open(file_path, mode="rb")
    # return StreamingResponse(ile_like, media_type="image/jpg")


def genPointToImgShow(lon, lat, code):

    plt = method_name(lon, lat, code)

    #plt.show()
    bytes_io = io.BytesIO()
    plt.savefig(bytes_io, format='png')
    bytes_io.seek(0)
    return  bytes_io


def method_name(lon, lat, code):
    # 地图标注
    figure, ax = plt.subplots(figsize=(10, 10))
    shp_files = ["./shp/coun/" + code + "/" + code + ".shp", "./shp/coun/" + code + "/" + code + ".shp"]
    num = 0
    for shp_file in shp_files:
        data = gpd.read_file(shp_file, encoding="utf-8")
        if num == 0:
            data.plot(ax=ax, edgecolor='#C0E5F7', facecolor='white', linewidth=12)
            data.plot(ax=ax, edgecolor='black', facecolor='white', linewidth=3)
        else:
            data.plot(ax=ax, edgecolor='grey', facecolor='white', linewidth=1)
        num = num + 1
    # Add annotations
    for x, y, label in zip(data.geometry.centroid.x, data.geometry.centroid.y, data['name']):
        # print(label)

        label, x, y = set_label(label, x, y)

        ax.annotate(label, xy=(x, y), xytext=(0, 0), textcoords="offset points", fontsize=10, color='black')
    for spine in plt.gca().spines.values():
        spine.set_visible(False)
    plt.xticks([])
    plt.yticks([])
    plt.scatter(lon, lat, color='red', label='热源点')
    return plt


def set_label(label, x, y):
    if label == '安顺市':
        x = x - 0.25
    if label == '六盘水市':
        y = y + 0.15
    if label == '黔南布依族苗族自治州':
        x = x - 0.45
        y = y - 0.15
        label = '黔南州'
    if label == '黔西南布依族苗族自治州':
        x = x - 0.35
        # y = y - 0.15
        label = '黔西南州'
    if label == '黔东南苗族侗族自治州':
        x = x - 0.35
        label = '黔东南州'
    return label, x, y


# Define the coordinates of the points
lon = []
lat = []
addcode = "520121"
#genPointToImgByCoun(lon, lat)
#genPointToImgShow(lon, lat, addcode)
genPointToImg(lon, lat, addcode,12)

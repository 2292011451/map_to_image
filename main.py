# !/usr/bin/python
# -*- coding: utf-8 -*-
# @time    : 2019/11/12 21:27
# @author  : Mo
# @function: post service of fastapi

# import os
# os.environ["PATH"] = "D:\\ProgramData\\anaconda3\\pkgs\\gdal-3.6.2-py311h4e7b5b2_3\\Lib\\site-packages\\osgeo;"+os.environ["PATH"]
# os.environ["PYTHONPATH"] = "D:\\ProgramData\\anaconda3\\pkgs\\gdal-3.6.2-py311h4e7b5b2_3\\Lib\\site-packages\\osgeo;"+os.environ["PATH"]

# from osgeo import gdal

import numpy as np
import uvicorn
from fastapi import FastAPI
from starlette.responses import StreamingResponse
from typing import List

import genImg



import nest_asyncio

nest_asyncio.apply()

app = FastAPI()


@app.post('/genPointToImg')
async def calculate(request_datas: List[genImg.PointForm]):
    # 获取经纬度
    lon = []
    lat = []
    # 解析经纬度
    for request_data in request_datas:
        lonNum = request_data.lon
        lon = np.append(lon, lonNum)
        latNum = request_data.lat
        lat = np.append(lat, latNum)
    img = genImg.genPointToImg(lon, lat, "520000", 20)
    return img


@app.post('/genPointToImg/{adcode}')
async def calculate(adcode: str, request_datas: List[genImg.PointForm]):
    # 获取经纬度
    lon = []
    lat = []
    # 解析经纬度
    for request_data in request_datas:
        lonNum = request_data.lon
        lon = np.append(lon, lonNum)
        latNum = request_data.lat
        lat = np.append(lat, latNum)
    img = genImg.genPointToImg(lon, lat, adcode, 20)
    return img


@app.post('/genPointToImg/{adcode}/{size}')
async def calculate(adcode: str, size: int, request_datas: List[genImg.PointForm]):
    # 获取经纬度
    lon = []
    lat = []
    # 解析经纬度
    for request_data in request_datas:
        lonNum = request_data.lon
        lon = np.append(lon, lonNum)
        latNum = request_data.lat
        lat = np.append(lat, latNum)
    img = genImg.genPointToImg(lon, lat, adcode, size)
    return img


@app.post('/genPointToImgShow')
async def calculate(request_datas: List[genImg.PointForm]):
    # 获取经纬度
    lon = []
    lat = []
    # 解析经纬度
    for request_data in request_datas:
        lonNum = request_data.lon
        lon = np.append(lon, lonNum)
        latNum = request_data.lat
        lat = np.append(lat, latNum)
    bytes_io = genImg.genPointToImgShow(lon, lat, "520000")

    return StreamingResponse(bytes_io, media_type="image/png")


@app.post('/genPointToImgShow/{adcode}')
async def calculateByAdcode(adcode: str, request_datas: List[genImg.PointForm]):
    # 获取经纬度
    lon = []
    lat = []
    # 解析经纬度
    for request_data in request_datas:
        lonNum = request_data.lon
        lon = np.append(lon, lonNum)
        latNum = request_data.lat
        lat = np.append(lat, latNum)
    bytes_io = genImg.genPointToImgShow(lon, lat, adcode)

    return StreamingResponse(bytes_io, media_type="image/png")



if __name__ == '__main__':
    uvicorn.run(
        app='main:app',
        host="0.0.0.0",
        port=8081,
        workers=1)


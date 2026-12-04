from datetime import datetime
import requests
import json

def ri3valeur(L):
    L1 = []
    for i in range(0, len(L), 3):
        L1.append(L[i])
    return L1

dateLyouma = datetime.today().strftime("%Y-%m-%d")
print
lyoumaName = datetime.today().strftime("%A")
jours = {'Monday': 'Lundi', 'Tuesday': 'Mardi', 'Wednesday': 'Mercredi', 'Thursday': 'jeudi', 'Friday': 'Vendredi',
         'Saturday': 'samedi', 'Sunday': 'Dimanche'}
Lyouma = jours[lyoumaName]
url = "https://api.open-meteo.com/v1/forecast?"
url = url + "latitude=31,51&longitude=-9,77"
url = url + "&hourly=temperature_2m"
url = url + "&hourly=windspeed_10m"
url = url + "&hourly=cloud_cover"
url = url + "&hourly=precipitation"
url = url + "&daily=sunrise"
url = url + "&daily=sunset"
url = url + "&start_date=" + dateLyouma
url = url + "&end_date=" + dateLyouma

response = requests.get(url)
response = requests.get(url).content.decode('utf-8')
data = json.loads(response)

daytemperature = data[0]["hourly"]["temperature_2m"]
windsliste = data[0]["hourly"]["windspeed_10m"]
cloudcover = data[0]["hourly"]["cloud_cover"]
precipitation = data[0]["hourly"]["precipitation"]
datesun = data[0]["daily"]["sunrise"]
dateset = data[0]["daily"]["sunset"]
import time
temps_local = time.localtime()
maintenant = temps_local.tm_hour

listetemperature = ri3valeur(daytemperature)
listcloud = ri3valeur(cloudcover)
listprecipitation = ri3valeur(precipitation)
sunr = int(datesun[0][11:13])
sunset = int(dateset[0][11:13])
def getImages(ListeCloud, ListePrecipitation, sunr, sunset, dataMeteo):
    for i, c in enumerate(ListeCloud):
        dic = dataMeteo[i]
        if i * 3 < sunr or i * 3 >= sunset:  #lil
            if c < 20 and ListePrecipitation[i] == 0:
                dic["image"] = "moon.jpeg"
            elif c < 60:
                if ListePrecipitation[i] > 0:
                    dic["image"] = "moon_rain.jpeg"
                else:
                    dic["image"] = "moon_cloud.jpeg"
            else:
                dic["image"] = "cloud_night.jpeg"

        else:  #nhar
            if c < 20 and ListePrecipitation[i] == 0:
                dic["image"] = "sun.jpeg"
            elif c < 60:
                if ListePrecipitation[i] > 0:
                    dic["image"] = "sun_rain.jpeg"
                else:
                    dic["image"] = "sun_cloud.png"
            else:
                dic["image"] = "cloud.jpg" 
    return dataMeteo



def DATa():
    DataMeteo = [{"temps": "", "temperature": "", "precipitation": "", "wind": "", "image": ""} for i in range(8)]
    for i in range(8):
        DataMeteo[i]["temps"] = i * 3
        DataMeteo[i]["temperature"] = listetemperature[i]
        DataMeteo[i]["precipitation"] = listprecipitation[i]
        DataMeteo[i]["wind"] = str(min([windsliste[0 + i * 3], windsliste[1 + i * 3], windsliste[0 + i * 3]])) + "_" + str(
            min([windsliste[0 + i * 3], windsliste[1 + i * 3], windsliste[0 + i * 3]]))
        DataMeteo[i]["image"] = getImages(listcloud, listprecipitation, sunr, sunset, DataMeteo)[i]["image"]
    return DataMeteo
datam = DATa()





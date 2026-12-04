
from flask import Flask, render_template, request, redirect, url_for
import getData
from models import WeatherForecast, db
from myapp import create_app

app = create_app()


# =====================================
# 1. Conversion des valeurs meteorologiques
# =====================================

def convertir(valeur):
    if isinstance(valeur, tuple):
        return float(valeur[0])

    if isinstance(valeur, str):
        return float(valeur.split('_')[0])

    return float(valeur)


# =====================================
# 2. Calcul de la distance
# =====================================

def distance(v, v2, car=None):

    d = 0

    for i in range(len(v)):

        r = convertir(v2[i])
        valeur = convertir(v[i])

        d += (valeur - r) ** 2

    return d ** 0.5


# =====================================
# 3. Distance de reference
# =====================================

def distanceRef(s, car=None):

    d = 0
    cards = len(s)

    if cards < 2:
        return 0

    for i in range(cards):

        for j in range(i + 1, cards):

            d += distance(s[i], s[j])

    return (2 * d) / (cards * (cards - 1))


# =====================================
# 4. Calcul du nombre de cartes proches
# =====================================

def cardspp(s, vt, car=None):

    if len(s) == 0:
        return 0

    dref = distanceRef(s)

    spp = []

    for v in s:

        if distance(v, vt) < dref:
            spp.append(v)

    return len(spp)


# =====================================
# 5. Calcul de la proportion
# =====================================

def propavrai(s, vt, car=None):

    if len(s) == 0:
        return 0

    return cardspp(s, vt) / len(s)


# =====================================
# 6. Page d'accueil
# =====================================

@app.route("/")
def home():

    l = [
        [
            getData.datam[i]['temperature'],
            getData.datam[i]['wind'],
            getData.datam[i]['precipitation']
        ]
        for i in range(8)
    ]

    good_data = WeatherForecast.query.filter_by(
        good_condition=True
    ).all()

    bad_data = WeatherForecast.query.filter_by(
        bad_condition=True
    ).all()

    data_listGOOD = []
    data_listBAD = []

    for data in good_data:

        data_listGOOD.append((
            data.temperature,
            data.wind_speed,
            data.humidity
        ))

    for data in bad_data:

        data_listBAD.append((
            data.temperature,
            data.wind_speed,
            data.humidity
        ))

    pb = []
    pv = []

    for i in range(8):

        pb.append(
            propavrai(data_listGOOD, l[i])
        )

        pv.append(
            propavrai(data_listBAD, l[i])
        )

    return render_template(
        'home.html',
        data=getData.datam,
        Lyouma=getData.Lyouma,
        act=getData.maintenant,
        val=data_listGOOD,
        vall=data_listBAD,
        p=pb,
        pp=pv
    )


# =====================================
# 7. Ajouter une bonne prevision
# =====================================

@app.route('/good_condition', methods=['GET', 'POST'])
def add_forecast():

    if request.method == 'POST':

        temperature = float(request.form['temperature'])

        humidity = float(request.form['rain'])

        wind_speed = float(
            request.form['wind'].split('_')[0]
        )

        new_forecast = WeatherForecast(
            temperature=temperature,
            wind_speed=wind_speed,
            humidity=humidity,
            good_condition=True,
            bad_condition=False
        )

        db.session.add(new_forecast)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('home.html')


# =====================================
# 8. Ajouter une mauvaise prevision
# =====================================

@app.route('/bad_condition', methods=['POST'])
def bad_condition():

    temperature = float(request.form['temperature'])

    humidity = float(request.form['rain'])

    wind_speed = float(
        request.form['wind'].split('_')[0]
    )

    new_forecast = WeatherForecast(
        temperature=temperature,
        wind_speed=wind_speed,
        humidity=humidity,
        good_condition=False,
        bad_condition=True
    )

    db.session.add(new_forecast)
    db.session.commit()

    return redirect(url_for('home'))


# =====================================
# 9. Afficher les previsions
# =====================================

@app.route("/view_forecasts")
def view_forecasts():

    forecasts = WeatherForecast.query.all()

    return render_template(
        'try.html',
        forecasts=forecasts
    )


# =====================================
# 10. Demarrage du serveur
# =====================================



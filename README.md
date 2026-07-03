# Cajamarca Rock

Empresa: Die For This Support
Gerencia: 
Área | Jefatura: 
Producto: 
Versión: 1.0.0
Python version: 

## **Fecha**

Creado el: 2025-01-01

## **Descripción**

Tipo de Proyecto: Segmentation

Descripción: Análisis del rock de Cajamarca

Este es un análisis sobre las bandas de rock de Cajamarca (Perú) en uno de los servicios de transmisión de música más usado (Spotify), que da acceso a millones de canciones y otros contenidos de artistas de todo el mundo.

Teniendo como referencia la playlist `Cajamarca Rock`, se obtienen los datos necesarios que permitan mostrar los géneros musicales, características de las canciones, y perfiles de los artistas.

Dataset: Playlist [Cajamarca Rock](https://open.spotify.com/playlist/0NEpA7QS9DDRHa3JsAtdcd?si=f540de1f3c6b4d47).

## **Pipeline**

`1. Read Data`➙`2. Split train-test`➙`3. Preprocess Data`➙`4. Train Model`➙<br>
&emsp; &emsp; ➙ `5.1 Register Model`<br>
&emsp; &emsp; ➙ `5.2 Update Registered Model`<br>

## **Tech Stack**

## **Ambiente Virtual**

Crear y activar ambiente virtual:

```commandline
cd cajamarca-rock

python3.10 -m venv caxa-rock
source caxa-rock/bin/activate
pip install --upgrade pip
```

Instalar las librerias necesarias para el desarrollo del proyecto, que se encuentran detalladas en el archivo `requirements.txt`:

```commandline
pip install -r requirements.txt

# Kernel
ipython kernel install --user --name=caxa-rock
```

## **Notebook**

Desarrollar las pruebas para obtener los datos y realizar los análisis respectivos.

```
notebook.py
```

## **Contacto**

Desarrollado por: Alan Grosso
Usuario | Alias: elchexxu
[Mail](alangrosso@gmail.com)
[Instagram](https://www.instagram.com/USUARIO/)
[Facebook](https://www.facebook.com/USUARIO)
[LinkedIn](https://www.linkedin.com/in/USUARIO/)
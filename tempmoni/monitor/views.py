import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Monitor


# API to receive sensor data from Pico / test script
@csrf_exempt
def receive_sensor(request):

    if request.method == "POST":

        data = json.loads(request.body)

        temperature = data.get("temp")
        humidity = data.get("hum")

        obj = Monitor.objects.first()

        if obj:
            obj.temperature = temperature
            obj.humidity = humidity
            obj.save()

        return JsonResponse({
            "status": "success",
            "message": "Sensor data updated"
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })


# Dashboard view
def dashboard(request):

    data = Monitor.objects.first()

    alert = False
    messages = []

    if data:

        # Temperature check
        if data.temperature < data.temp_min:
            alert = True
            messages.append("Temperature too low!")

        elif data.temperature > data.temp_max:
            alert = True
            messages.append("Temperature too high!")
        else:
            messages.append("Temperature Normal")

        # Humidity check
        if data.humidity < data.humi_min:
            alert = True
            messages.append("Humidity too low!")

        elif data.humidity > data.humi_max:
            alert = True
            messages.append("Humidity too high!")
        else:
            messages.append("Humidity Normal")

    context = {
        "data": data,
        "alert": alert,
        "message": " | ".join(messages)
    }

    return render(request, "dashboard.html", context)
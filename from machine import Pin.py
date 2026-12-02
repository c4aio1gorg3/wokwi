from machine import Pin

botao_pin = Pin(14, Pin.IN, Pin.PULL_UP)
led_pin = Pin(19, Pin.OUT)

while True:
    if botao_pin.value() == 0:
        led_pin.value(1)
        print("Botão pressionado")
    else:
        led_pin.value(0)

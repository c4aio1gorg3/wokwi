from machine import Pin, ADC
import time

adc_ldr = ADC(Pin(34))

adc_ldr.atten(ADC.ATTN_11DB)


while True:
    
    valor_adc = adc_ldr.read() 
    
    percentual_luz = (valor_adc / 4095) * 100

    print(f"Valor ADC: {valor_adc:<4} | Luminosidade: {percentual_luz:.1f} %")

    time.sleep(0.5)

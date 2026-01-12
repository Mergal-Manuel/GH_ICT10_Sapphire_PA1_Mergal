from pyscript import document, display

def temperature_get(e):

    faren = float(document.getElementById('temp').value)
    celsius = (faren - 32)/1.8
    outPutCels = float(round(celsius, 1))

    
    if celsius > 37.8:

        display(f'Your temperature ({outPutCels}°C) indicates a fever.', target='output1')
    else:
        display(f'Your temperature ({outPutCels}°C) does not indicate a fever.', target='output1')
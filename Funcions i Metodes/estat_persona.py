def estat_persona(edat):
    if edat < 18:
        estat = "Menor d'edat"
        descripcio = "No ha arribat a la majoria d'edat"
    elif edat < 65:
        estat = "Adult"
        descripcio = "Persona major d'edat"
    else:
        estat = "Jubilat"
        descripcio = "Persona en edat de jubilació"

    return estat, descripcio

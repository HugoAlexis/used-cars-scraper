import psycopg
from src.used_cars.models.site import Site


try:
    # Crear un sitio
    site = Site.create(
        name='Ejemplo', 
        base_url = 'https:www.example.com'
    )
except:
    site = Site.from_value("name", "Ejemplo")
    

print(site.site_id)
print(site.name)


# Recuperar un sitio por ID
site = Site.from_id(site.site_id)
if site is not None:
    print(site.name)

# Recuperar todos los sitios
sites = Site.get_all()
for site in sites:
    print(site.site_id, site.name)
# Estudio DMARC en tiendas online de España (diciembre de 2026)

¿Cuántas grandes tiendas online españolas protegen su dominio frente a la suplantación de identidad por correo (phishing con su nombre)? Analizamos los registros públicos SPF y DMARC de **113 dominios** de tiendas y marcas con venta online en España, en ocho sectores.

📄 **Estudio completo, con gráficos y explicación:** https://emailot.com/guias/estudio-dmarc-tiendas-online/

## Resultados principales

| Indicador | Resultado |
|---|---|
| Dominios con registro DMARC publicado | 93 % |
| DMARC aplicado de verdad (`p=reject` o `p=quarantine`) | 75 % |
| — rechazan los correos falsos (`p=reject`) | 41 % |
| — los mandan a spam (`p=quarantine`) | 35 % |
| **Sin protección efectiva** (sin DMARC o con `p=none`) | **25 %** |
| — DMARC solo en modo observación (`p=none`) | 18 % |
| — sin DMARC | 7 % |
| Dominios con SPF | 99 % |
| SPF con terminación permisiva (`~all`) | 25 % |

Porcentajes redondeados. Datos del 16 de diciembre de 2026.

## Resultados por sector

Porcentaje de dominios sin protección efectiva (sin DMARC o con `p=none`), de peor a mejor. Datos en [`datos/resultados-por-sector.csv`](datos/resultados-por-sector.csv).

| Sector | Dominios | Sin DMARC | `p=none` | Sin protección |
|---|---:|---:|---:|---:|
| Belleza, salud y farmacia | 15 | 2 | 5 | 47 % |
| Libros, ocio y juguetes | 9 | 1 | 2 | 33 % |
| Hogar, bricolaje y deporte | 14 | 0 | 4 | 29 % |
| Grandes almacenes y marketplaces | 9 | 0 | 2 | 22 % |
| Viajes y transporte | 9 | 0 | 2 | 22 % |
| Electrónica y tecnología | 14 | 1 | 2 | 21 % |
| Supermercados y alimentación | 14 | 2 | 1 | 21 % |
| Moda y complementos | 29 | 2 | 2 | 14 % |
| **Total** | **113** | **8** | **20** | **25 %** |

## Metodología

- **Muestra:** 120 dominios de tiendas y marcas con venta online en España, elegidos por notoriedad en ocho sectores. Se excluyeron 7 sin registro MX (no reciben correo en ese dominio): el análisis cubre 113 dominios.
- **Qué se mide:** si el dominio publica SPF y cómo termina (`-all`, `~all`), y si publica DMARC en `_dmarc.dominio` y con qué política (`p=`).
- **Cómo:** consultas DNS públicas (DNS sobre HTTPS de Cloudflare) el 16 de diciembre de 2026. No se envió ningún correo ni se probó ningún sistema.
- **Límites:** no se mide DKIM, porque exige conocer el selector de cada remitente. La muestra son marcas conocidas, no todas las tiendas online.
- **Sin nombres:** no publicamos resultados por empresa. El objetivo es la foto del sector, no señalar a nadie.

## Reproducirlo con tus propios dominios

[`comprobar_dmarc.py`](comprobar_dmarc.py) consulta MX, SPF y DMARC de una lista de dominios con DNS sobre HTTPS y saca un CSV. Solo usa la librería estándar de Python 3:

```bash
python3 comprobar_dmarc.py mis_dominios.txt > resultados.csv
```

Para revisar un solo dominio en el navegador (SPF, DKIM y DMARC, con explicación en español), usa el [comprobador gratuito de Emailot](https://emailot.com/herramientas/comprobador-email/).

## Cómo citar

> Emailot (2026). *Estudio sobre DMARC en tiendas online de España (diciembre de 2026)*. https://emailot.com/guias/estudio-dmarc-tiendas-online/

Los datos se publican bajo licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es): puedes usarlos y reproducirlos libremente citando la fuente con un enlace al estudio. El script, bajo licencia MIT.

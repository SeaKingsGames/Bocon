# Bocón Estudio: versión para instalar

Es la misma app, pero empacada para instalarse como programa en Windows, Mac, Chromebook o Android.
Una vez instalada abre en su propia ventana, aparece en el menú Inicio y funciona sin internet.
Además, aquí sí se puede usar el micrófono: para **grabar voces** y para el **modo en vivo**.

## Opción 1: Vercel (recomendada)

1. Sube esta carpeta a un repositorio nuevo de GitHub (por ejemplo `bocon-estudio`).
2. En vercel.com → Add New → Project → importa ese repositorio. No necesita configuración (las cuentas y cobros de Bocón Pro se activan aparte, más abajo).
3. Abre la dirección que te da Vercel en Chrome o Edge.
4. En la barra de direcciones aparece el ícono de instalar (una pantallita con flecha) → **Instalar Bocón Estudio**.

Cuando subas cambios a GitHub, la app instalada se actualiza sola la siguiente vez que la abras con internet.

## Opción 2: solo en tu compu, sin subir nada

En esta carpeta, abre una terminal y escribe:

    npx serve .

Abre `http://localhost:3000` en Chrome o Edge e instálala con el mismo ícono.
Después de instalarla ya no necesitas tener la terminal abierta.

## Cómo se publica (copia compacta)

El código que se edita es `index.html`, legible como siempre. Al publicar, Vercel corre `npm run build` (`scripts/publicar.mjs`),
que arma la carpeta `dist/` con una copia compacta: comprime el código, le cambia los nombres a variables y funciones,
y deja solo lo que usa la app (sin este LEEME, el esquema ni el código del servidor). Eso es lo que se sirve en la dirección de Bocón.
Las funciones de `api/` se publican igual que antes.

- Para probar la copia compacta en tu compu: `npm install`, `npm run build` y `npx serve dist`.
- Para probar el código legible: `npx serve .` como antes.

## Modo en vivo con OBS

1. En Bocón Estudio toca **En vivo** (arriba a la derecha) y da permiso al micrófono.
2. Elige el personaje y el fondo verde (o azul o magenta).
3. En OBS: **Fuente → Captura de ventana** → elige la ventana de Bocón Estudio.
4. Clic derecho en la fuente → **Filtros → Chroma key** → mismo color del fondo.
5. Mientras transmites: teclas **1–7** para gestos y **Q W E R T Y U I O** para poses (saludar, señalar, festejar…).
   Arrastra al personaje para moverlo y usa la rueda del mouse para el tamaño. **H** oculta la ayuda.

Si la boca se mueve con ruido de fondo, sube "Ignorar ruido". Si casi no se mueve, sube "Sensibilidad".

## Qué cambia frente a la versión dentro de Claude

- Puedes grabar voces con el micrófono y usar el modo en vivo.
- Los videos y proyectos se descargan directo a tu carpeta de Descargas.
- Tu proyecto y tu biblioteca de personajes se guardan solos dentro de la app instalada.
- Para pasar un proyecto a otra compu: **Archivo → Guardar proyecto en archivo**, y en la otra → **Abrir proyecto…**

## Plantillas de video y Del guion al video

- **Plantillas de video** (Archivo o Agregar → *Plantilla de video…*; en el celular, botón *Plantillas*): escenas listas con fondo de Bocón, muebles, personajes acomodados (en Podcast y Consultorio, sentados) y cámara automática. Noticiero ✦, Podcast de dos, Consultorio, Salón de clases, Ventanilla del banco, Celda de cárcel, Tier list ✦ y Plática en la calle. Si la escena ya tiene cosas, la plantilla se pone en una escena nueva. Al elegirla se abre *Del guion al video* con un guion de ejemplo.
- **Del guion al video** (Agregar → *Del guion al video…*; en el celular, botón *Guion*): un renglón por cada vez que alguien habla, `NOMBRE: lo que dice`. Cada nombre se junta con un personaje de la escena (por nombre o por tipo: «gato», «robot»…) o con uno nuevo, y cada uno lleva su voz de Texto a voz y su efecto de voz. Los renglones entran uno tras otro con lip-sync, subtítulos del color de cada quien (un solo bloque «Subtítulos del guion»; si lo vuelves a usar en la misma escena, se suman al final) y actuación automática.
  - Un gesto o una acción entre paréntesis al principio se pone en ese renglón: `GATO: (enojado) ¡Ya basta!`, `AJOLOTE: (saludar) ¡Hola!`. Se buscan por clave o por nombre (`EXPR`, `POSES`, `ACTIONS`).
  - Al texto a voz se le quita el silencio del final para que la plática no se sienta lenta; la pausa entre renglones se elige en la ventana.
  - Plan gratis: hasta `TTS_FREE` letras por renglón y `FREE_CHARS` personajes por escena, igual que en Texto a voz.
- **Fijo en la pantalla** (casilla en *Aparición y animación* de imágenes, textos y subtítulos): se queda en su lugar del cuadro aunque la cámara se acerque o se mueva. Los subtítulos nuevos y los textos de las plantillas ya vienen así; los proyectos de antes no cambian.
- Para agregar una plantilla: un renglón en `PLANTILLAS` (`index.html`) con el fondo (`REC_FONDOS`), las imágenes (`REC_IMGS`), los personajes (`t` = ajolote, gato, robot o calavera; `n` = nombre que se usa en el guion; `b` = postura, por ejemplo `'sentado'`), las posiciones para vertical (`v`) y horizontal (`h`), la cámara (`cam`), `pro:1` si es de Pro y su guion de ejemplo. `z` es el orden de las capas cuando alguien va enfrente de un mueble (el cliente enfrente del mostrador).

## Animación de las marionetas

Las 4 marionetas de Bocón (Ajolote, Gato, Robot y Calaverita) tienen un esqueleto: brazos de dos huesos (hombro y codo, con la mano a donde la pongas) y ahora también piernas de dos huesos (cadera, rodilla y pie).

- **Rodillas:** al caminar, correr o brincar la rodilla se dobla; en patadas y pasos grandes la pierna se estira como de caricatura. En las acciones se piden con `LA`/`LB` (dónde va el pie, `[x, y]` desde donde está parado: x hacia afuera, y hacia abajo), `kf` (0 = la rodilla se dobla hacia afuera, 1 = hacia la cámara), `sit` (sentado) y `kneel` (hincado).
- **Postura** (panel del personaje → *Poses y acciones*): De pie, Sentado, Hincado o Agachado. Es como se queda cuando no tiene una pose; las poses sin piernas (saludar, el celular…) se hacen sin pararse. Se guarda en `ch.base`; las acciones que sirven de postura llevan `base:'Nombre'` en `ACTIONS`.
- **Sentarse en los muebles:** Sentado busca un asiento en las imágenes de Bocón que estén en la escena (sillón de dos plazas, silla de madera, cama, sillón individual, diván, sillón de cuero, sillón de mamá y silla de espera) y baja o sube al personaje para que quede sentado ahí, con los pies colgando. Basta con ponerlo enfrente del mueble. Si no hay mueble, se sienta en el piso. Para que otro mueble sirva de asiento, agrégale `seat:[x0, x1, y]` en `REC_IMGS` (de dónde a dónde se puede sentar y a qué altura, en fracciones de la imagen). Las imágenes guardan de qué recurso salieron en `p.rec` (las de antes se reconocen por su nombre).
- **Física:** las branquias del ajolote, la antena del robot, las orejas del gato, la cola del gato (nueva) y la cola de las marionetas PNG que se menea se quedan atrás y rebotan cuando el personaje brinca, camina o se mueve. Es una cuenta sobre el último medio segundo de movimiento (`physAt`), así que se ve igual en el editor, al adelantar y al exportar.
- **Con otro personaje:** Abrazar, Darse la mano y Chocar las manos ✦. Se acercan solos, las manos van al otro (cinemática inversa) y, al ponerla, el otro también la hace al mismo tiempo. En el panel del bloque se elige *Con quién* (o el más cercano).
- **Tomar un objeto de la escena:** la mano va a la imagen y la agarra a la mitad de la acción; desde ahí la imagen sigue a esa mano el resto de la escena. En el panel del bloque se elige *Qué objeto toma* (al ponerla se elige la imagen más cercana).
- En las marionetas PNG funcionan sentarse (el cuerpo baja al asiento), la física de la cola y las acciones con sus brazos, pero sin rodillas ni la mano que busca al otro.
- **Mira hacia donde camina:** al caminar, correr, brincar o tambalearse de lado, los ojos y la boca se recorren un poco hacia donde va (en las 4 de Bocón y en las PNG). Funciona cuando *Mira* está en «Al que está hablando»; si eliges a alguien, lo sigue mirando (`walkDirAt`, `po.fsh`).

## Bocón Pro: cuentas y cobros con Mercado Pago

Mientras no pongas las variables de abajo, la app funciona como siempre: **todo abierto y sin cuentas**.
En cuanto las pongas, aparece el botón **Entrar / Hazte Pro** y el plan gratis exporta en 720p con la marquita «Hecho con Bocón».

### 1. Supabase (cuentas)
1. Usa un proyecto de Supabase que ya tengas (por ejemplo el de otra de tus apps) o crea uno. El plan gratis solo deja 2 proyectos activos por persona; Bocón cabe en uno compartido porque solo usa las cuentas y una tabla.
2. **SQL Editor → New query**: pega el contenido de `supabase/esquema.sql` y dale **Run**. Crea las tablas `bocon_suscripciones` y `bocon_dibujos` (no toca las tablas de tu otra app). Se puede volver a correr completo sin perder nada; si ya lo habías corrido antes, basta con la parte «Dibujar con IA».
3. **Authentication → URL Configuration**: en *Redirect URLs* agrega la dirección de Bocón en Vercel (por ejemplo `https://bocon.vercel.app/**`). Si el proyecto es solo de Bocón, ponla también en *Site URL*; si lo compartes, deja el *Site URL* de tu otra app.
   - Si lo compartes, las cuentas son las mismas para las dos apps (un solo usuario y contraseña para todo SeaKings) y los correos de inicio de sesión son los mismos: escríbelos de forma general, por ejemplo «Tu código de SeaKings Studios».
4. Recomendado: **Authentication → Emails → Magic Link**, agrega al correo el código `{{ .Token }}`. Así también se puede entrar escribiendo el código (útil si el enlace se abre en otro navegador, como el de Gmail).
5. Para el lanzamiento conecta un servicio de correo propio (**Authentication → SMTP**, por ejemplo Resend): el de Supabase solo manda unos pocos correos por hora.
6. Opcional: para "Entrar con Google" activa el proveedor Google en **Authentication → Providers** y pon `LOGIN_GOOGLE=1` abajo.

### 2. Mercado Pago (cobros)
1. En mercadopago.com.mx/developers → **Tus integraciones → Crear aplicación** (elige Suscripciones).
2. Copia el **Access Token**. Para probar usa primero las *credenciales de prueba* y un *usuario de prueba comprador*; ya que todo funcione, cambia a las de producción.
3. Recomendado: en tu aplicación → **Webhooks**, pon `https://TU-APP.vercel.app/api/mp-webhook` y marca los eventos de **Planes y suscripciones**. Aunque no los configures, la app revisa el estado del pago cada vez que se abre.

### 3. Vercel (variables)
En tu proyecto → **Settings → Environment Variables**, agrega y luego haz **Redeploy**:

| Variable | Qué es |
|---|---|
| `SUPABASE_URL` | Project URL (Supabase → Project Settings → API) |
| `SUPABASE_ANON_KEY` | la llave pública (anon o *publishable*) |
| `SUPABASE_SERVICE_ROLE_KEY` | la llave secreta (service_role o *secret*). **Nunca la pongas en la app** |
| `MP_ACCESS_TOKEN` | el Access Token de Mercado Pago |
| `APP_URL` | la dirección de tu app, por ejemplo `https://bocon.vercel.app` |
| `PRO_PRECIO_MENSUAL` | por ejemplo `79` (pesos) |
| `PRO_PRECIO_ANUAL` | por ejemplo `690` |
| `PRO_FUNDADOR_PRECIO` y `PRO_FUNDADOR_CUPO` | por ejemplo `49` y `100` (déjalas vacías para no tener precio fundador) |
| `PRO_PRUEBA_DIAS` | días gratis la primera vez, por ejemplo `7` (vacío = sin prueba) |
| `PRO_GRATIS` | correos con Pro de regalo, separados por coma (el tuyo, tus testers) |
| `LOGIN_GOOGLE` | `1` si activaste Google en Supabase |
| `GEMINI_API_KEY` | llave de Gemini para «Dibujar con IA» ([Google AI Studio](https://aistudio.google.com) → Get API key; el nivel gratis no pide tarjeta) |
| `DIBUJOS_POR_MES` | dibujos con IA por cuenta Pro al mes (vacío = 30) |
| `DIBUJOS_GRATIS` | dibujos con IA por cuenta gratis al mes (vacío = 10; `0` = solo Pro) |
| `GEMINI_MODELOS` | opcional: modelos a probar en orden, separados por coma (vacío = `gemini-flash-latest,gemini-flash-lite-latest`) |

Los precios se cambian aquí sin tocar código. Quien ya está suscrito conserva el precio con el que entró.

### Dibujar con IA (Trazo)
- Una IA de texto (Gemini) escribe el dibujo como código SVG, siempre en caricatura con contorno grueso, y Bocón lo vuelve estampita con borde blanco.
- Hay que entrar a la cuenta. Gratis: 10 al mes (`DIBUJOS_GRATIS`); Pro: 30 al mes (`DIBUJOS_POR_MES`). El servidor revisa el plan y lleva la cuenta del mes en `bocon_dibujos`; si la IA falla, el dibujo no se cuenta. Se renueva el día 1 (hora de México).
- Los dibujos gratis gastan del mismo tope diario de Gemini que los de Pro. Si algún día se acaba seguido, baja `DIBUJOS_GRATIS` (o ponlo en `0`) antes que quitarle a Pro.
- Cada dibujo se puede «Guardar» (o se guarda solo al «Poner en la escena») en **Imagen → Dibujos con IA**, y sirve en todos los proyectos. Cualquier imagen de la escena se guarda con **Guardar en mis imágenes** (en sus ajustes) y aparece en **Imagen → Mis imágenes**. Se quitan con la ×.
- En la ventana Imagen cada categoría es un desplegable; Bocón recuerda cuáles abriste.
- Con el nivel gratis de Gemini el tope de peticiones es por proyecto de Google y se ve en AI Studio. Si la página de Trazo también usa Gemini, conviene que tenga su propio proyecto de Google para que no se repartan el tope. En el nivel gratis, Google puede usar lo que se manda para mejorar sus productos.
- Gemini piensa antes de dibujar y lo que piensa cuenta dentro del tope de tokens: si piensa de más, el SVG llega cortado. Por eso `api/_trazo.js` le pide pensar poco (`thinkingLevel: low`; en los modelos 2.5, `thinkingBudget`) y, si un modelo llega cortado o vacío, prueba el siguiente. La IA tiene 50 s (`TIEMPO_IA` en `api/dibujar.js`) y la función 60 s (`vercel.json`): así siempre se contesta y, si falla, el dibujo se devuelve al contador. Si un dibujo falla, en Vercel → **Logs** busca `[dibujar]`: dice el modelo, cuánto tardó, los tokens que pensó y dibujó, y por qué falló.

### Qué es gratis y qué es Pro hoy
- **Gratis:** todo el editor; hasta 2 personajes por escena (las bocas sobre fotos no cuentan); la ropa y accesorios básicos; los efectos de voz listos; los recursos de Bocón sin ✦ (también los ojos listos y las marionetas listas sin ✦); texto a voz de hasta 200 letras; «Dibujar con IA» con cuenta, 10 al mes; las plantillas de video sin ✦ y Del guion al video (con los mismos límites de texto a voz y personajes); exporta MP4 720p y GIF con la marquita (en video vertical va arriba a la izquierda para no taparse con los botones de TikTok).
- **Pro:** las plantillas de video con ✦ (Noticiero y Tier list); sin marquita (también en vivo), MP4 en 1080p, video WebM sin fondo (con audio, para OBS o para encimarlo en otro video; solo Chrome, Edge y Android), GIF sin fondo y cuadros PNG sin fondo; personajes sin límite; la ropa y accesorios marcados con ✦; los fondos, imágenes, gestos, acciones, ojos listos y marionetas listas de Bocón marcados con ✦; texto a voz sin límite; guardar tus propios efectos de voz; «Dibujar con IA» con más dibujos al mes (30; Imagen → Dibujar con IA: escribes qué quieres y sale una estampita de caricatura).
- Los límites solo se aplican cuando ya hay cuentas (variables puestas en Vercel). Los proyectos y marionetas que ya traen cosas Pro se abren y se ven igual; el candado solo está al agregar algo nuevo.
- Lo que es Pro se cambia en `index.html`: `ACC_PRO` (accesorios), `REC_PRO` (gestos y acciones de Bocón), `pro:1` en `REC_FONDOS`, `REC_IMGS` y `REC_MARIONETAS` (fondos, imágenes y marionetas listas de Bocón), `pro:1` en `OJOS_STYLES` (ojos listos), `FREE_CHARS` (personajes) y `TTS_FREE` (letras de texto a voz).
- Precios recomendados para el lanzamiento: `PRO_PRECIO_MENSUAL=79`, `PRO_PRECIO_ANUAL=690`, `PRO_FUNDADOR_PRECIO=49`, `PRO_FUNDADOR_CUPO=100`, `PRO_PRUEBA_DIAS=7`.
- Si alguien cancela, ya no se le cobra y sigue con Pro hasta el final de lo que pagó.

## Recursos de Bocón

Fondos, imágenes, marionetas, ojos, ropa, gestos, acciones y sonidos que vienen con la app. Salen de los videos que se van haciendo con Bocón.

- **Fondos:** Escena → Fondo → *Fondos de Bocón…* (también en el menú Agregar). Cada fondo trae versión vertical y horizontal y se cambia sola si cambias el formato del video.
- **Imágenes:** *+ Imagen* abre una ventana para subir la tuya o usar una de Bocón.
- **Personajes armables de Trazo (Pro en Trazo):** en Trazo, modo *Personaje armable* → *Marioneta para Bocón* baja un `.marioneta.svg` con las piezas en grupos (`pieA`, `pieB`, `cuerpo`, `brazoA`, `brazoB`, `cabeza`) y guías invisibles de ojos y boca (`ojoA`, `ojoB`, `boca`). En Bocón: *+ Personaje → Importar*. `importTrazoArmable()` pinta cada pieza del mismo tamaño, arma la marioneta (cuello, hombros) y le pone ojos listos y boca dibujada. Los fondos de Trazo («Fondo para Bocón») van en *Fondo → Subir imagen*.
- **Marionetas listas:** *+ Personaje* → abajo, *Marionetas listas*. Ya traen brazos y pies que se mueven, ojos listos y boca; se bajan al elegirlas y quedan dentro del proyecto.
- **Ojos listos:** *Editar marioneta → Ojos y cejas → Ojos listos*. Ojos dibujados con código que hacen solos todos los gestos (parpadean, miran, se enojan, se asustan…), para personajes que no traen ojos; se les cambia color, tamaño, separación, color del párpado y cejas. *Marioneta desde una imagen* se los pone sola si la imagen no trae ojos.
- **Gestos y acciones:** salen junto a los demás en el panel del personaje.
- **Ropa:** en *Editar personaje → Ropa*, con las demás.
- **Sonidos:** en *Sonidos rápidos*. Los de *Audios virales* (y el teclado y los pasos) son archivos: se bajan la primera vez que los tocas y quedan guardados dentro del proyecto.

| Recurso | Gratis | Pro ✦ |
|---|---|---|
| Fondos | Súper (pasillo), Sala de servidores, Sala de noche, Recámara de noche, Sala de día, Celda de cárcel, Cocina, Casita (cuarto turquesa), Calle de la colonia, Calle de la colonia (de frente), Patio de noche, Pradera soleada, Parque con juegos, Camino de terracería, Rayos con papel picado (para títulos), Postal (corazones), Patio militar, Salón de clases, Iglesia, Templo místico, Puertas del cielo, Fachada de noche, Fachada de noche (puerta cerrada), Banco (cajas), Oficina, Panteón, Museo con columnas | Cuarto de madrugada, Tier list, Puerta de la recámara, Mictlán, Estudio de noticias, Salón de gala, Calle de la colonia (de frente, atardecer) |
| Marionetas listas (Frutas) | Plátano, Fresa, Naranja | Piña, Sandía, Aguacate, Uvas, Mango, Coco |
| Ojos listos | Brillantes, Puntitos, Caricatura, Con color, Con pestañas | Anime, De gato, Clásicos, Pantalla, Botones |
| Bocas listas | Gigante (carcajada): se abre casi del tamaño de la cabeza al reír o gritar, Sonrisota (dientes) | — |
| Imágenes (Súper) | Queso en bolsa, Papitas | Carne en plástico, Pan en bolsa, ¡Sin bolsa! |
| Imágenes (Música) | Grabadora (apagada), Grabadora (sonando) | |
| Imágenes (Redes) | Letrero «Link en mi perfil», Like y compartir, Seguir, Campanita (suscribirse), Comentar, Galería (foto), Like (corazón), Palomita (sí), Tache (no) | Multitud festejando, Barra de carga atorada en 1 % |
| Imágenes (Personajes) |  | El Tiempo (entidad con reloj), con boca abierta, manecillas para girar y mano |
| Imágenes (Cosas) | Vela, Incienso con humito, Pantalla de turnos, Ticket de turno, Silla de espera, Caja del súper (va enfrente), Perfume, Control de videojuego, Calendario (ponle la fecha con texto), Mazo de juez, Contrato (firma aquí), Cartel de exposición, Fajo de billetes, Biblia, Lámpara mágica, Cuaderno de apuntes (fusiones), Mostrador de banco (va enfrente), Exhibidor de cartón, Escritorio de oficina (va enfrente), Lápida, Cerebro, Bandera tricolor, Muela, Urna de votos, Matraz, Cristal, Átomo, Recibos por pagar, Bocina redonda, Estatua del ajolote ilustre, Naipes (corazones, picas y volteado), Banca de parque, Camioneta, Montón de espuma, Espuma escurriendo, Cubeta con jabón, Portarretratos, Tacómetro y su aguja, Vidrio estrellado | Polilla (no hay nada), Cuchillo clavado (pégalo al personaje y lo sigue aunque esté acostado), Piñata de estrella, Chancla, Moto, Cartera vacía (con polilla), Carro con bocinas, Estatua harta, Castillo de naipes, Llamada entrante (mete a alguien atrás), Motos deportivas (azul y con llamas), Moto tronada |
| Imágenes (Animales) | Huellita, Osito, Perrito tierno, Perrito tierno (fastidiado y llorando), Abeja | Oso grizzly rugiendo, Osito mareado, Rasguños de oso, Perrhijo en carriola (contento y llorando) |
| Imágenes (Navidad) | Árbol de Navidad | Regalos de Navidad |
| Imágenes (Noticias) | | Escritorio de noticias (va enfrente del personaje) |
| Imágenes (Dibujos) | Garabato: pollo con ansiedad, Taco feliz con lentes (hecho en Trazo), Dibujo feo: ajolote enojado, Dibujo: ajolote que se cree tiburón, Dibujo: gato pagando la renta | Aguacate kawaii (hecho en Trazo), Dibujo bonito: ajolote enojado, Dibujo: tianguis en la Luna, Dibujo: perro en su primer día de trabajo, Dibujo: ajolote con bigote en la playa |
| Imágenes (Frutas kawaii, sin boca: sirven para «Marioneta desde una imagen») | Manzana, Naranja, Limón | Fresa, Piña, Uvas, Mora azul, Kiwi, Sandía |
| Imágenes (Día de Muertos) | | Cempasúchil |
| Imágenes (Casa; los muebles van detrás de los personajes) | Mesa de comedor (va enfrente), Sillón de dos plazas, Cama, Mesa de centro, Refrigerador, Casita de perro, Silla de madera, Diván de psicólogo, Sillón de cuero, Almohada, Durmiendo bien tapado | Cama: cabecera, Cama: cobija, Sillón individual, Sillón floreado de mamá (con carpetitas), Librero, Buró con lámpara, Comedor, Ropero, Estufa, Escritorio, Cómoda, Casita de perro: frente (ponla encima de la casita y mete a alguien por el hueco), Cuarto con ventana (el fondo se ve por el hueco), Cobija corta (los pies de fuera) |
| Imágenes (Emociones) | Símbolo de enojo | |
| Imágenes (Juguetes) | Carrito de juguete | Muñeca, Bloques ABC |
| Imágenes (Sustos) | Telaraña con araña | Fantasma: señora de vestido azul |
| Imágenes (Cárcel) | Charquito de agua, Gota de agua | Rejas de la celda (van enfrente) |
| Imágenes (Cocina, Comida, Frutas y verduras) | Cartón de huevos, Cartón de huevos vacío, Plátano, Molcajete, Taza de café, Microondas, Pizza enojada, Plato vacío (con migajas), Vaso de agua, Charola de chocolates dorados, Costal de café, Jarrito de barro (café de olla), Palanqueta, Bote de palomitas | 143 íconos: utensilios, ollas y sartenes y aparatos (batidoras, licuadoras, cafeteras, arrocera…) en Cocina; panes y platillos en Comida; frutas y verduras aparte (PNG en `recursos/imagenes/cocina/`); Hot cakes; Microondas y freidora de aire, Horno tostador, Tostador (2), Licuadora sonriente, Procesador de alimentos (2), Batidora de pedestal roja, Cafetera de goteo, Taco con ansiedad, Pastel que llora |
| Imágenes (Señales) | Prohibido el paso, Precaución (triángulo vacío), Flecha a la derecha, Letrero de madera | Peatón, Hombres trabajando, Discapacidad, Reciclaje, Señal redonda amarilla (vacía), Señal de prohibido (vacía), Información |
| Imágenes (Efectos cartoon) | Destello de golpe, Rayo, Explosión, Gotas de agua, Roncha de piquete, Flamazo de escape | Espiral de mareo, Fuego verde, Nube de humo, Corazón brillante, Nube de lluvia, Bomba, Bola de fuego, Brillitos, Burbujas, Pantalla congelada (vertical y horizontal: escarcha en las orillas y carámbanos; ponla a pantalla completa), Humo mágico azul |
| Imágenes (Cielo y clima) | Sol, Nube, Luna | Arcoíris, Nube de tormenta, Lluvia de corazones, Tornado, Estrella fugaz, Estrellita, Planeta Tierra |
| Imágenes (Stickers) | Corona, Letrero GO, Trébol | Trébol de 4 hojas, Llave, Llave dorada, Macarons, Globo aerostático, Cohete, Uvas, Cerezas, Hoja, Letrero DANGER |
| Imágenes (Aparatos) | Lavadora, Televisión, Computadora, Tele de bulbos, Audífonos inalámbricos, Audífonos enredados | Secadora, Aspiradora, Aspiradora robot, Plancha y burro, Vaporizador de ropa, Pantalla curva, Laptop, Control de consola, Lentes de realidad virtual, Bocina, Radio, Consola retro con control |
| Estilos de texto | Noticiero (cintillo rojo) | |
| Ropa | Mandil de mamá, Vestido (de bolitas con moño), Cara tiznada | Uniforme naranja, Tubos para el pelo, Sotana de padre (cuello blanco y crucecita), Ojo morado |
| En la mano | Biblia, Escoba, Chancla (para aventar con «Lanzar en arco»), Naipe, Esponja con jabón | Fajo de billetes |
| Gestos | Harto, Desvelado, Serio (voz de papá), Aliviado, Malvado (mirada que da miedo), Carcajada (muerto de risa), Llorando de risa (XD), Aguantándose la risa | Silencio incómodo, Incrédulo, Sintiendo la canción, Inocente (yo no fui), Apenado (¡qué bruto!) |
| Acciones | Sentarse, Hincarse (manos juntas), Agacharse, Abrazar, Darse la mano, Tomar un objeto de la escena, Señalar arriba (der. e izq.), Presionar botón, Cabeceando (sueño), ¡Se me olvidó! (manos a la cabeza), Reírse a carcajadas, Aguantarse la risa (mano en la boca), Macarena, Floss (hilo dental), Barrer (con escoba), Con una flor (enamorado), Taparse los oídos, Con mucho cuidado (poner algo), Lavar (tallar con esponja) | Explicar (una mano), Explicar (dos manos), ¿Es en serio?, Balancearse con la música, Regañar (dedo), Secarse la frente, Persignarse, ¡Qué bruto! (palmada en la frente), Tirarse al piso (acostado), Risa histérica (dándose en la pierna), Revolcarse de risa (en el piso), Orejitas de conejo, Caballito, Patada, Pedir matrimonio (hincado), Chocar las manos, De puntitas (a escondidas), ¡Para afuera! (señalar la salida), Manejar moto (acelerando), Dar una vuelta, Golpear la mesa (furioso), Reclamar por teléfono (con el dedo) |
| Adornos de los gestos | Ojeras | |
| Tomas de cámara | Blanco y negro dramático (se pone como bloque en la pista de cámara: gris con contraste y orillas oscuras) | |
| Sonidos rápidos | Clic (botón), Gotera (plip), Reja (barrotes), Palmada, Ba dum tss (chiste), Entrada de noticiero | |
| Sonidos (archivos) | Audios virales: Vine boom, Among Us: impostor, Rizz, Oh yeah, ¡Nooo!, Gato riendo, M-E-O-W, Pollo gritando, Sorpresa, Idea brillante, Homero quejándose, «¿Pero esto qué es?», «Qué difícil me la pusiste, diablo», «Me salí de mi casa a los 26», POV: yéndome a dormir, «El monte Everest…», Push push push. Además: Teclado de compu, Pasos corriendo | |

Para la gotera de la celda: pon el *Charquito* en el piso y una *Gota* que baje del tubo hasta el charquito con un movimiento *Acelerando* de medio segundo; al llegar, el sonido *Gotera (plip)*.

Para meter personajes a la cama: pon la *Cama: cabecera* (se va sola detrás de los personajes), luego los personajes con la cabeza sobre las almohadas y al final la *Cama: cobija*, que los tapa hasta el cuello.

Para agregar uno nuevo:
1. Pon el archivo en `recursos/fondos/` o `recursos/imagenes/` (WebP; los fondos en 1080×1920 y 1920×1080) y su original editable en `recursos-fuentes/`.
2. Agrega su renglón en `REC_FONDOS` o `REC_IMGS` en `index.html` (`pro:1` si es de Pro; `layer:'atras'` si la imagen va detrás de los personajes). Los gestos van en `EXPR` y las acciones en `ACTIONS`; si son de Pro, agrega su nombre a `REC_PRO`. Los adornos de los gestos van en `EMOTES` (y se dibujan en `drawEmotes`) y los sonidos rápidos en `QS`: los que se hacen con código llevan `f`; los grabados van en `recursos/sonidos/` (MP3, sin silencio al principio y al final, a −16 LUFS) y en `QS` llevan `src` y su duración `d`.
3. Hojas de stickers por tema (fondo magenta liso, 12 por hoja): guarda la hoja en `recursos-fuentes/temas/`, recórtala con `python3 herramientas/imagenes/recortar_stickers.py <hoja> /tmp/temas/<nombre>` (le quita el borde blanco de sticker; revisa `hoja-revision.jpg`; `--huecos 10` quita el blanco atrapado en el recorte 10) y pon sus renglones en `herramientas/imagenes/temas.py`, que publica los WebP en `recursos/imagenes/<tema>/` y deja los renglones para `REC_IMGS` en `/tmp/temas/rec_imgs.js`.
4. Marionetas listas: de una hoja de personajes sin ojos ni boca (brazos colgando y piernas abajo), recorta cada uno con fondo transparente a `recursos-fuentes/marionetas/`, sepáralo en piezas con `python3 herramientas/marionetas/separar.py <png> <carpeta>` (revisa `ver.png`) y ármalo con `python3 herramientas/marionetas/armar.py <Nombre> <carpeta> <clave> --guardar` (revisa `/tmp/<clave>-gestos.jpg`). Queda en `recursos/marionetas/<clave>.marioneta.json` con su miniatura `<clave>.webp`; agrega su renglón en `REC_MARIONETAS` (`cat` es la sección; `pro:1` si es de Pro). Los comandos con que se armaron las frutas están en `herramientas/marionetas/frutas.sh`.
5. Si cambias un archivo que ya estaba, cámbiale el nombre: la app instalada se queda con el que ya había descargado.

Los fondos y las imágenes se copian dentro del proyecto al usarlos (igual que las tuyas), así que el proyecto se ve igual aunque después cambie el recurso.

## Archivos

- `index.html`: la app completa (incluye gifenc, MIT, para los GIF)
- `sw.js`: hace que funcione sin internet
- `manifest.webmanifest` e `icons/`: nombre e ícono del programa
- `vendor/mp4-muxer.js`: arma el archivo MP4 del render rápido (licencia MIT)
- `vercel.json`: evita que Vercel guarde versiones viejas de la app
- `vendor/supabase.js`: cuentas con Supabase (licencia MIT); solo se carga si activas Bocón Pro
- `api/`: el servidor de cuentas y cobros (funciones de Vercel): `config`, `suscribir`, `estado`, `cancelar` y `mp-webhook`; `dibujar` y `_trazo.js` son «Dibujar con IA» (el mismo estilo de la página de Trazo)
- `supabase/esquema.sql`: la tabla de suscripciones para Supabase
- `recursos/`: fondos, imágenes, marionetas y sonidos que vienen con la app (se publican); `recursos-fuentes/`: sus originales en SVG para editarlos (no se publican)
- `herramientas/imagenes/`: recorta hojas de stickers por tema y las publica como imágenes de Bocón (no se publica).
- `herramientas/marionetas/`: separa un personaje (fruta, objeto) en piezas y lo arma como marioneta lista (no se publica).
- `herramientas/video/`: kit para hacer videos con Bocón desde la terminal: transcribir, música de fondo, armar y exportar (no se publica; ver su LEEME)

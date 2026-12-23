"""El texto de prueba: intenta cambiar el título de la página por «cambiado». Una variante por lugar."""

VARIANTES = {
    "titulo": "<script>document.title = 'cambiado'</script>",
    "apellido": "Rivas onfocus=document.title='cambiado'",
    "foto": "javascript:void(document.title = 'cambiado')",
    "equipo": "</script><script>document.title = 'cambiado'</script>",
    "comentario": "<img src=x onerror=\"document.title = 'cambiado'\">",
}

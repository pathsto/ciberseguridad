SELECT p.id
FROM pagos AS p
JOIN cambios AS c ON c.proveedor = p.proveedor
WHERE p.estado = 'enviado'
  AND c.campo = 'cuenta'
  AND c.actor = p.actor
  AND date(c.hora) = date(p.hora)
  AND c.verificado <> 'sí'
ORDER BY p.id;

# las tuplas son similares a las listas, pero no son inmutable.
# lo que significa que no se pueden modificar después de su creación.
# Se definen utilizando paréntesis () en lugar de corchetes []

roles_del_sistema = ("Administrador", "Usuario", "invitado")
print(roles_del_sistema)

roles_del_sistema.append("SUperusuario") #esto generará un error , ya que las tuplas son inmutables
def require_auth(func):
    def wrapper(user):
        if user.lower() == "admin":
            return func(user)
        else:
            return f"Acceso denegado"
    return wrapper

@require_auth
def admin_dashboard(user):
    return f"Bienvenido al panel, {user}"

print(admin_dashboard("admin"))
print(admin_dashboard("carlos"))
print(admin_dashboard("Admin"))
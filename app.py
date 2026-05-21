import html
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

# Llave secreta para la seguridad de sesiones y mensajes flash
app.secret_key = 'agencyx-secure-session-key-2026'

@app.route('/')
def home():
    """Rinde la página de Inicio (Home)."""
    return render_template('home.html')

@app.route('/about')
def about():
    """Rinde la página de Nosotros (About Us)."""
    return render_template('about.html')

@app.route('/services')
def services():
    """Rinde la página de Servicios."""
    return render_template('services.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """
    Rinde el formulario de contacto y gestiona el envío mediante peticiones POST.
    Envía mensajes flash de confirmación de éxito a la vista responsiva.
    """
    if request.method == 'POST':
        # Recuperar parámetros del formulario
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()
        
        # Validación del lado del servidor
        if not name or not email or not subject or not message:
            flash("Todos los campos del formulario son obligatorios. Por favor, inténtalo de nuevo.", "danger")
            return redirect(url_for('contact'))
            
        # Sanitizar el nombre para prevenir ataques XSS al renderizar en el mensaje flash
        safe_name = html.escape(name)
        
        # Enviar notificación flash exitosa
        flash(f"¡Gracias, {safe_name}! Tu mensaje ha sido enviado con éxito. Nos comunicaremos contigo muy pronto.", "success")
        return redirect(url_for('contact'))
        
    return render_template('contact.html')

@app.route('/usuario/<username>')
def user_profile(username):
    """
    Rinde un perfil de usuario dinámico adaptado según el parámetro de la URL.
    Actividad de profundización.
    """
    # Sanitizar el parámetro username
    clean_username = html.escape(username.strip())
    
    return render_template('user.html', username=clean_username)

# Asegurar que la aplicación NO se ejecute con debug=True en producción
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)

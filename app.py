from helium import *
import time

# 1. Open Firefox
start_firefox()

# 2. Visit the admin page
go_to("http://localhost:5123/admin")

# 3. Wait a moment for the page to load (Helium waits automatically, 
#    but this ensures the form is ready)
time.sleep(2)

# 4. Fill the login form
#    Note: If your form uses different labels, change the text below.
#    Common alternatives: 'Email', 'User name', 'Password', 'Sign in'
write('cupcake', into='Username')
write('PrettyCupcake@123', into='Password')

# 5. Click the login button
#    Common alternatives: 'Log in', 'Sign in', 'Submit'
click('Login')

# Optional: Keep the browser open to see the result
time.sleep(5)

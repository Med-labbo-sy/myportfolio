from django.shortcuts import render,redirect
from datetime import datetime
from django.contrib import messages
from .forms import ContactForm
#from django.core.mail import send_mail
from django.core.mail import EmailMessage
# Create your views here.


# Accueil
def Accueil(request):
    context = {
        'year': datetime.now().year,
    }
    return render(request, 'myportfolio/accueil.html', context)


    # Apropos

def Apropos(request):
        return render(request, 'myportfolio/apropos.html')



def Projets(request):
        return render(request, 'myportfolio/projets.html')



#def Competences(request):
       # return render(request, 'myportfolio/competences.html') {{ skill }}


def Competences(request):
    skills = [
        "Java", "Python", "PHP", "SQL", "MongoDB", "Django",
        "JavaScript", "PostgreSQL", "HTML", "CSS", "MySQL", "SQLite",
        "Bootstrap", "Tailwind CSS", "Git", "UML", "Laravel"
    ]
    return render(request, "myportfolio/competences.html", {"skills": skills})






def Contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            nom = form.cleaned_data['nom']
            email = form.cleaned_data['email']
            objet = form.cleaned_data['objet']
            message_user = form.cleaned_data['message']

            # Construction du message
            sujet = f"Nouveau message - {objet}"

            contenu = f"""
Nom : {nom}
Email : {email}
Objet : {objet}

Message :
{message_user}
            """

            # Email sécurisé avec reply_to
            email_message = EmailMessage(
                subject=sujet,
                body=contenu,
                from_email="mamadoulabbos88@gmail.com",
                to=["mamadoulabbos88@gmail.com"],
                reply_to=[email]   # ✔ fonctionne dans EmailMessage
            )

            email_message.send()

            messages.success(request, "Votre message a été envoyé avec succès !")
            return redirect("Contact")  # éviter renvoi multiple POST

        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
    else:
        form = ContactForm()

    return render(request, "myportfolio/contact.html", {"form": form})



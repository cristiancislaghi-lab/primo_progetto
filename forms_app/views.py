from django.shortcuts import render
from .forms import FormContatto
from django.http import HttpResponse

# Create your views here.
def contatti(request):
    if request.method == "POST":
        form = FormContatto(request.POST)
        if form.is_valid():
            print("Il form è Valido!")
            print("NOME: ", form.cleaned_data["nome"])
            print("COGNOME: ", form.cleaned_data["cognome"])
            print("EMAIL: ", form.cleaned_data["email"])
            print("CONTENUTO: ", form.cleaned_data["contenuto"])

            print("Salvo il contatto nel database")
            nuovo_contatto = form.save()
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)



            return HttpResponse("<h1>Grazie per averci contattato!</h1>")
    else:
        form = FormContatto()
    context = {"form": form}
    return render(request, "contatto.html", context)

def listaContatti (request, pk=None):
    if pk==None:
        contatti = FormContatto.objects.all()
    else:
        giornalisti = get_object_or_404(Giornalista, pk=pk)
    context= {
        'giornalisti': giornalisti,
    }
    return render (request, 'lista_giornalisti.html', context)
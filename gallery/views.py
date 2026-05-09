from django.shortcuts import render, redirect, get_object_or_404
from .models import Artwork
from .forms import ArtworkForm


def home(request):

    artworks = Artwork.objects.all()

    if request.method == 'POST':

        form = ArtworkForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = ArtworkForm()

    return render(request, 'home.html', {
        'form': form,
        'artworks': artworks
    })


def delete_artwork(request, id):

    artwork = get_object_or_404(Artwork, id=id)

    artwork.delete()

    return redirect('home')


def update_artwork(request, id):

    artwork = get_object_or_404(Artwork, id=id)

    if request.method == 'POST':

        form = ArtworkForm(
            request.POST,
            request.FILES,
            instance=artwork
        )

        if form.is_valid():
            form.save()
            return redirect('home')

    else:

        form = ArtworkForm(instance=artwork)

    return render(request, 'update.html', {
        'form': form
    })
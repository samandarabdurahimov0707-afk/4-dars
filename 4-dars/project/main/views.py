from django.db.models import Exists, OuterRef, Value, BooleanField
from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from django.contrib.auth.decorators import login_required

from .models import Category, News, Comment, NewLike
from .forms import NewsForm, CommentForm


def home(request):
    categories = Category.objects.all()
    if request.user.is_authenticated:
        if request.GET.get('q'):
            news = News.objects.filter(
                newlike__user=request.user,
                published=True
            ).annotate(
                is_like=Value(True, output_field=BooleanField())
            )

        else:
            news = News.objects.filter(published=True).annotate(
                is_like = Exists(
                    NewLike.objects.filter(
                        user=request.user,
                        new=OuterRef('pk')
                    )
                )
            )
    else:
        news = News.objects.filter(published=True)
    context = {
        'categories': categories,
        'news': news,
        'title': "Kitoblar olami"
    }
    return render(request, 'main/index.html', context)


def new_detail(request, new_id):
    new = News.objects.get(id=new_id)
    categories = Category.objects.all()
    comments = Comment.objects.filter(new=new).order_by('-created')

    new.views += 1
    new.save()

    context = {
        'new': new,
        'categories': categories,
        'form': CommentForm(),
        'comments': comments
    }

    return render(request, 'main/detail.html', context)


def new_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(id=category_id)
    news = News.objects.filter(category=category)

    context = {
        'categories': categories,
        'news': news,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


def add_new(request: HttpRequest):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = NewsForm(data=request.POST, files=request.FILES)
            if form.is_valid():
                new = form.save()
                return redirect('detail', new_id=new.pk)
        else:
            form = NewsForm()
        context = {
            'form': form
        }
        return render(request, 'main/add_new.html', context)
    else:
        return redirect('home')


def update_new(request, new_id: int):
    new = News.objects.get(id=new_id)

    if request.method == 'POST':
        form = NewsForm(data=request.POST, files=request.FILES, instance=new)
        if form.is_valid():
            form.save()
            return redirect('detail', new_id=new.id)

    form = NewsForm(instance=new)
    context = {
        'form': form
    }
    return render(request, 'main/add_new.html', context)


def delete_new(request, new_id: int):
    new = News.objects.get(id=new_id)
    if request.method == 'POST':
        new.delete()
        return redirect('home')
    context = {
        'new': new
    }
    return render(request, 'main/confirm_delete.html', context)

@login_required(login_url='home')
def save_comment(request, new_id: int):
    new = News.objects.get(id=new_id)
    if request.method == 'POST':
        form = CommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.new = new
            comment.user = request.user
            comment.save()
    return redirect('detail', new_id=new.pk)


@login_required(login_url='home')
def update_comment(request, new_id: int, comment_id: int):
    comment = Comment.objects.get(id=comment_id, new_id=new_id)
    context = {}
    if request.user == comment.user:
        if request.method == 'POST':
            form = CommentForm(data=request.POST, instance=comment)
            if form.is_valid():
                form.save()
                return redirect('detail', new_id=new_id)
        context['form'] = CommentForm(instance=comment)
    return render(request, 'main/update_comment.html', context)


@login_required(login_url='home')
def delete_comment(request, comment_id: int):
    comment = Comment.objects.get(pk=comment_id)
    if comment.user == request.user or request.user.is_superuser:
        if request.method == 'POST':
            new_id = comment.new.pk
            comment.delete()
            return redirect('detail', new_id=new_id)
        return render(request, 'main/confirm_delete_comment.html', {'comment': comment})
    else: return redirect('home')

@login_required(login_url='home')
def add_like_for_new(request, new_id: int):
    new_like, created = NewLike.objects.get_or_create(new_id=new_id, user=request.user)
    if not created:
        new_like.delete()
    return redirect(request.META.get('HTTP_REFERER', 'home'))


from django.shortcuts import render, redirect
from blogs.models import *
from django.db.models import Q

def home_page(request):

    data = BlogModel.objects.all()

    return render(request, 'home.html', {'data': data})

def blog_list_page(request):

    data = BlogModel.objects.all()

    search = request.GET.get('search')

    if search:
        data = BlogModel.objects.filter(
            Q(title__icontains = search)|
            Q(author_name__icontains = search)|
            Q(content__icontains = search)
        )

    return render(request, 'blog_list.htm', {'data': data})

def delete_blog(request, c_id):

    BlogModel.objects.get(id = c_id).delete()

    return redirect('blog_list_page')

def add_blog(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        author_name = request.POST.get('author_name')
        category = request.POST.get('category')
        publish_date = request.POST.get('publish_date')
        content = request.POST.get('content')
        blog_image = request.FILES.get('blog_image')

        BlogModel(
            title = title,
            author_name = author_name,
            category = category,
            publish_date = publish_date,
            content = content,
            blog_image = blog_image
        ).save()

        return redirect('blog_list_page')

    return render(request, 'add-blog.html')

def edit_blog(request, c_id):

    data = BlogModel.objects.get(id = c_id)

    if request.method == 'POST':
        title = request.POST.get('title')
        author_name = request.POST.get('author_name')
        content = request.POST.get('content')
        category = request.POST.get('category')
        publish_date = request.POST.get('publish_date')
        blog_image = request.FILES.get('blog_image')
    
        data.title = title
        data.author_name = author_name
        data.content = content
        data.category = category
        data.publish_date = publish_date
        if blog_image:
            data.blog_image = blog_image
        data.save()

        return redirect('blog_list_page')

    return render(request, 'edit-blog.html', {'data': data})
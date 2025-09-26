def author_genre_filter(queryset, params):
    author = params.get('author')
    genre = params.get('genre')

    if author:
        queryset = queryset.filter(author__contains=author)
    if genre:
        queryset = queryset.filter(genre__icontains=genre)
    return queryset
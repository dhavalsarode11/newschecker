from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import NewsItem

@api_view(['POST'])
def check_news(request):
    text = request.data.get("text", "")

    # Mock classification (no AI yet)
    if "election" in text.lower():
        verdict = "Rumor"
        explanation = "Contains unverified claims about elections."
    else:
        verdict = "Real"
        explanation = "No suspicious patterns found."

    # Save to DB
    news_item = NewsItem.objects.create(
        text=text,
        verdict=verdict,
        explanation=explanation
    )

    return Response({
        "id": news_item.id,
        "verdict": verdict,
        "explanation": explanation
    })


@api_view(['GET'])
def list_news(request):
    verdict_filter = request.GET.get("verdict")
    verified_filter = request.GET.get("verified")

    news_items = NewsItem.objects.all()

    if verdict_filter:
        news_items = news_items.filter(verdict__iexact=verdict_filter)

    if verified_filter is not None:
        if verified_filter.lower() in ["true", "1"]:
            news_items = news_items.filter(verified=True)
        elif verified_filter.lower() in ["false", "0"]:
            news_items = news_items.filter(verified=False)

    data = news_items.values("id", "text", "verdict", "explanation", "verified")
    return Response(list(data))

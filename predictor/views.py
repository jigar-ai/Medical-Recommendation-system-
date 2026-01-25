from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Prediction
from .utils import get_predicted_value, helper

@login_required
def home(request):

    context = {}

    if request.method == "POST":
        symptoms = request.POST.get("symptoms")

        # ML prediction
        disease, unknown = get_predicted_value(symptoms.split(","))

        if disease:

            # Save to MySQL
            Prediction.objects.create(
                user=request.user,
                symptoms=symptoms,
                disease=disease
            )

            # Extra details
            desc, precautions, medicines, diet, workout = helper(disease)

            context = {
                "predicted_disease": disease,
                "description": desc,
                "precautions": precautions,
                "medicines": medicines,
                "diet": diet,
                "workout": workout,
            }

    return render(request, "index.html", context)

from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,DeleteView,UpdateView
from .models import Tasks
from django.urls import reverse_lazy
import json
from django.http import JsonResponse
from .ai_utils import model  # import Gemini model


from .models import Tasks
from .ai_utils import analyze_tasks

def Index(request):
    # Get all task titles
    all_titles = list(Tasks.objects.values_list("title", flat=True))

    # Call AI only if tasks exist
    ai_result = analyze_tasks(all_titles) if all_titles else "No tasks to analyze."

    return render(request, "core/index.html", {
        "AI": ai_result,
        "tasks": Tasks.objects.all()
    })


class ListViewExample(ListView):
    model = Tasks
    template_name = "core/List.html"
    context_object_name = "taskmatch"

    def get_queryset(self):
        query = self.request.GET.get("q")
        print(query)
        if query:
            # Filter tasks by query
            checking =   Tasks.objects.filter(title__icontains=query)
            print(checking)
            return checking
         
        else:
            # Return all tasks
            return Tasks.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add an extra variable 'taskmatch' to use in template
        query = self.request.GET.get("q")
        if query:
            context['taskmatch'] = Tasks.objects.filter(title__icontains=query)
        else:
            context['taskmatch'] = Tasks.objects.all()
        alltasks = Tasks.objects.all()
        context['complete_count'] = alltasks.filter(complete=True).count()
        context['pending_count'] = alltasks.filter(complete=False).count()

        return context




class update(UpdateView):
    model = Tasks
    fields = ["description","complete"] 
    context_object_name = "task"
    template_name = "core/update.html"
    success_url  = reverse_lazy("startingpage")

    def form_valid(self, form):
        response = super().form_valid(form)
        print("✅ Updated successfully!")
        print(form.cleaned_data)
        return response
    
#     def form_valid(self, form):
# This is a method override.
# Django automatically calls form_valid() when the submitted form passes all validations.
# The parameter form is the form instance containing all user input (already validated).
# response = super().form_valid(form)
# super() calls the parent class’s version of form_valid() (from UpdateView, CreateView, or FormView).
# The parent method does important work, like:
# Saving the object to the database (if it’s a ModelForm).
# Redirecting the user to get_success_url() (like back to the list or detail page).

    def form_invalid(self, form):
        print("❌ Form is invalid!")
        print(form.errors)
        return super().form_invalid(form)

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
        
    #     # You can manually add any "form" data here if you want default values
    #     # context['title_placeholder'] = self.object.title
    #     context['description_placeholder'] = self.object.description
    #     context['complete'] = self.object.complete
    #     context['created'] = self.object.created
    #     return context

class createform(CreateView):
    model = Tasks
    fields = "__all__" 
    template_name = "core/taskform.html"
    success_url = reverse_lazy("startingpage")

    
  

class deletetask(DeleteView):
    model = Tasks
    template_name = "core/deletetask.html"
    success_url = reverse_lazy("startingpage")



def ask_ai(request):
    # If user opens /ask-ai/ in browser (GET request)
    if request.method == "GET":
        return JsonResponse({"message": "AI endpoint working — send POST only."})

    # If POST request (chatbot message)
    import json
    data = json.loads(request.body)

    question = data.get("question", "")

    # Call Gemini model
    response = model.generate_content(question)

    return JsonResponse({"reply": response.text})


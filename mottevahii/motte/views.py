from django.shortcuts import render
from .models import TableData
from django.shortcuts import render, redirect
from django.contrib import messages
import datetime
import calendar
import json
from django.http import HttpResponse, JsonResponse
from django.template.loader import get_template
from weasyprint import HTML
from datetime import datetime,date
from .models import TableData
from rest_framework.decorators import api_view, permission_classes
# def table_view(request):
#     data = TableData.objects.all()  # Fetch data sorted by date & category
#     return render(request, 'home.html', {'data': data})
from django.db.models import Sum



from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import TableData
import datetime
from calendar import monthrange

class EntryAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    key_mapping = {
        "inputG0": "gg1", "inputF0": "hg1", "inputT0": "tg1",
        "inputG1": "gh1", "inputF1": "hh1", "inputT1": "th1",
        "inputG2": "go1", "inputF2": "ho1", "inputT2": "to1",

        "inputG3": "gg2", "inputF3": "hg2", "inputT3": "tg2",
        "inputG4": "gh2", "inputF4": "hh2", "inputT4": "th2",
        "inputG5": "go2", "inputF5": "ho2", "inputT5": "to2",

        "inputG6": "gg3", "inputF6": "hg3", "inputT6": "tg3",
        "inputG7": "gh3", "inputF7": "hh3", "inputT7": "th3",
        "inputG8": "go3", "inputF8": "ho3", "inputT8": "to3",

        "inputG9": "gg4", "inputF9": "hg4", "inputT9": "tg4",
        "inputG10": "gh4", "inputF10": "hh4", "inputT10": "th4",
        "inputG11": "go4", "inputF11": "ho4", "inputT11": "to4",

        "inputG12": "gg5", "inputF12": "hg5", "inputT12": "tg5",
        "inputG13": "gh5", "inputF13": "hh5", "inputT13": "th5",
        "inputG14": "go5", "inputF14": "ho5", "inputT14": "to5",
        
        "inputG15": "gg1_5", "inputF15": "hg1_5", "inputT15": "tg1_5",
        "inputG16": "gh1_5", "inputF16": "hh1_5", "inputT16": "th1_5",
        "inputG17": "gt1_5", "inputF17": "ht1_5", "inputT17": "tt1_5",

        "inputG18": "gg6", "inputF18": "hg6", "inputT18": "tg6",
        "inputG19": "gh6", "inputF19": "hh6", "inputT19": "th6",
        "inputG20": "go6", "inputF20": "ho6", "inputT20": "to6",

        "inputG21": "gg7", "inputF21": "hg7", "inputT21": "tg7",
        "inputG22": "gh7", "inputF22": "hh7", "inputT22": "th7",
        "inputG23": "go7", "inputF23": "ho7", "inputT23": "to7",

        "inputG24": "gg6_7", "inputF24": "hg6_7", "inputT24": "tg6_7",
        "inputG25": "gh6_7", "inputF25": "hh6_7", "inputT25": "th6_7",
        "inputG26": "go6_7", "inputF26": "ho6_7", "inputT26": "to6_7",

        "inputG27": "gg1_7", "inputF27": "hg1_7", "inputT27": "tg1_7",
        "inputG28": "gh1_7", "inputF28": "hh1_7", "inputT28": "th1_7",
        "inputG29": "go1_7", "inputF29": "ho1_7", "inputT29": "to1_7"
    }

    reverse_mapping = {v: k for k, v in key_mapping.items()}

    def get(self, request):
        date_str = request.query_params.get("date")
        month = request.query_params.get("month")
        year = request.query_params.get("year")

        if date_str:
            try:
                date_parsed = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                return Response({"error": "Invalid date format. Use YYYY-MM-DD"}, status=400)

            try:
                dt_obj = TableData.objects.get(date=date_parsed)
                inputs = {
                    self.reverse_mapping[field]: getattr(dt_obj, field, 0)
                    for field in self.reverse_mapping
                }
                return Response({"id": dt_obj.id, "date": str(dt_obj.date), "inputs": inputs})
            except TableData.DoesNotExist:
                return Response({}, status=200)

        elif month is not None and year is not None:
            if not month.strip() or not year.strip():
                return Response({"error": "Month and year cannot be empty"}, status=400)
            try:
                month = int(month)
                year = int(year)
            except ValueError:
                return Response({"error": "Month and year must be valid integers"}, status=400)

        else:
            # Default to current month and year
            today = date.today()
            month = today.month
            year = today.year

        try:
            _, last_day = monthrange(year, month)
            start_date = date(year, month, 1)
            end_date = date(year, month, last_day)

            entries = TableData.objects.filter(date__range=(start_date, end_date)).order_by("date")
            result = []
            for entry in entries:
                inputs = {
                    self.reverse_mapping[field]: getattr(entry, field, 0)
                    for field in self.reverse_mapping
                }
                result.append({
                    "id": entry.id,
                    "date": str(entry.date),
                    "inputs": inputs
                })
            return Response(result, status=200)
        
        except Exception as e:
            return Response({"error": str(e)}, status=500)
            


        


    def post(self, request):
        try:
            data = request.data
            date_str = data.get("date")
            inputs = data.get("inputs", {})
            record_id = data.get("id")

            if not date_str or not isinstance(inputs, dict):
                return Response({"error": "Missing or invalid data"}, status=400)

            try:
                date_parsed = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                return Response({"error": "Invalid date format. Use YYYY-MM-DD"}, status=400)

            # Determine if this is an update or a new record
            if record_id:
                dt_obj = TableData.objects.filter(id=record_id).first()
                if not dt_obj:
                    return Response({"error": "Record not found"}, status=404)
                message = "Data updated successfully."
            else:
                dt_obj, created = TableData.objects.get_or_create(date=date_parsed)
                message = "New data created." if created else "Existing record updated."

            # Set values from inputs
            for input_key, model_field in self.key_mapping.items():
                setattr(dt_obj, model_field, inputs.get(input_key, 0))
            dt_obj.date = date_parsed
            dt_obj.save()

            return Response({
                "success": message,
                "id": dt_obj.id
            }, status=200)

        except Exception as e:
            return Response({"error": str(e)}, status=500)
        
    def destroy(self, request, pk=None):
        try:
            obj = self.get_object()
            obj.delete()
            return Response(status=204)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

@api_view(['DELETE'])
@permission_classes([permissions.AllowAny])
def delete_entry(request, pk):
    try:
        obj = TableData.objects.get(pk=pk)
        obj.delete()
        return Response({"success": "Deleted"}, status=204)
    except TableData.DoesNotExist:
        return Response({"error": "Not found"}, status=404)
    except Exception as e:
        return Response({"error": str(e)}, status=400)





class MonthlyReportListAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        reports = TableData.objects.all().order_by('date')
        response = {}

        if reports.exists():
            response["month"] = reports.first().date.strftime('%B')
            response["year"] = reports.first().date.year

            # Pre-compute all required sums
            agg = reports.aggregate(
                sum_tt1_5=Sum("tt1_5"),
                sum_to6_7=Sum("to6_7"),
                sum_tg1_5=Sum("tg1_5"),
                sum_tg6_7=Sum("tg6_7"),
                sum_th1_5=Sum("th1_5"),
                sum_th6_7=Sum("th6_7"),
            )

            res_data = []
            for itm in reports:
                data = {
                    "date": itm.date.strftime("%Y-%m-%d"),
                    "entry_1_5_total": itm.tt1_5,
                    "entry_6_7_total": itm.to6_7,
                    "entry_total": int(itm.tt1_5) + int(itm.to6_7),

                    "egg_1_5": itm.tg1_5,
                    "egg_6_7": itm.tg6_7,
                    "egg_total": int(itm.tg1_5) + int(itm.tg6_7),

                    "banana_1_5": itm.th1_5,
                    "banana_6_7": itm.th6_7,
                    "banana_total": int(itm.th1_5) + int(itm.th6_7),

                    "cost_1_5": int(itm.tt1_5) * 6,
                    "cost_6_7": int(itm.to6_7) * 6,
                    "cost_total": (int(itm.tt1_5) + int(itm.to6_7)) * 6
                }
                res_data.append(data)

            response["data"] = res_data
            response["total"] = {
                "c_entry_1_5_total": agg["sum_tt1_5"],
                "c_entry_6_7_total": agg["sum_to6_7"],
                "c_entry_total": agg["sum_tt1_5"] + agg["sum_to6_7"],

                "c_egg_1_5": agg["sum_tg1_5"],
                "c_egg_6_7": agg["sum_tg6_7"],
                "c_egg_total": agg["sum_tg1_5"] + agg["sum_tg6_7"],

                "c_banana_1_5": agg["sum_th1_5"],
                "c_banana_6_7": agg["sum_th6_7"],
                "c_banana_total": agg["sum_th1_5"] + agg["sum_th6_7"],

                "c_cost_1_5": agg["sum_tt1_5"] * 6,
                "c_cost_6_7": agg["sum_to6_7"] * 6,
                "c_cost_total": (agg["sum_tt1_5"] + agg["sum_to6_7"]) * 6
            }

        return Response(response)




# def update_table(request):
#     if request.method == "POST":
#         print(request.POST)
#         try:
#             id = request.POST.get('id')
#             # print(id,"++++++++++")
#             dt_obj = TableData.objects.get(id=id)
            
#             # Validate that the necessary fields are present in the request
#             if not id or not dt_obj:
#                 raise ValueError("Invalid ID or missing data")

#             # dt_obj.date = request.POST.get("date",datetime.datetime.now())
#             date_str = request.POST.get("date",0)  # Get the string from the form
#             print(date_str,"--------++++---------------")
#             if date_str:
#                 # Convert the string to a datetime object, then extract just the date
#                 dt_obj.date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
#             else:
#                 # If no date is provided, use the current date
#                 dt_obj.date = datetime.datetime.now().date()

#             # First row for ಗಂಡು (Male)
#             dt_obj.gg1 = request.POST.get("gg1",0)
#             print()
#             dt_obj.gh1 = request.POST.get("gh1",0)
#             dt_obj.go1 = request.POST.get("go1",0)

#             dt_obj.gg2 = request.POST.get("gg2",0)
#             dt_obj.gh2 = request.POST.get("gh2",0)
#             dt_obj.go2 = request.POST.get("go2",0)

#             dt_obj.gg3 = request.POST.get("gg3",0)
#             dt_obj.gh3 = request.POST.get("gh3",0)
#             dt_obj.go3 = request.POST.get("go3",0)

#             dt_obj.gg4 = request.POST.get("gg4",0)
#             dt_obj.gh4 = request.POST.get("gh4",0)
#             dt_obj.go4 = request.POST.get("go4",0)

#             dt_obj.gg5 = request.POST.get("gg5",0)
#             dt_obj.gh5 = request.POST.get("gh5",0)
#             dt_obj.go5 = request.POST.get("go5",0)

#             dt_obj.gg1_5 = request.POST.get("gg1_5",0)
#             dt_obj.gh1_5 = request.POST.get("gh1_5",0)
#             dt_obj.gt1_5 = request.POST.get("gt1_5",0)

#             dt_obj.gg6 = request.POST.get("gg6",0)
#             dt_obj.gh6 = request.POST.get("gh6",0)
#             dt_obj.go6 = request.POST.get("go6",0)

#             dt_obj.gg7 = request.POST.get("gg7",0)
#             dt_obj.gh7 = request.POST.get("gh7",0)
#             dt_obj.go7 = request.POST.get("go7",0)

#             dt_obj.gg6_7 = request.POST.get("gg6_7",0)
#             dt_obj.gh6_7 = request.POST.get("gh6_7",0)
#             dt_obj.go6_7 = request.POST.get("go6_7",0)

#             dt_obj.gg1_7 = request.POST.get("gg1_7",0)
#             dt_obj.gh1_7 = request.POST.get("gh1_7",0)
#             dt_obj.go1_7 = request.POST.get("go1_7",0)

#             # Second row for ಹೆಣ್ಣು (Female)
#             dt_obj.hg1 = request.POST.get("hg1",0)
#             dt_obj.hh1 = request.POST.get("hh1",0)
#             dt_obj.ho1 = request.POST.get("ho1",0)

#             dt_obj.hg2 = request.POST.get("hg2",0)
#             dt_obj.hh2 = request.POST.get("hh2",0)
#             dt_obj.ho2 = request.POST.get("ho2",0)

#             dt_obj.hg3 = request.POST.get("hg3",0)
#             dt_obj.hh3 = request.POST.get("hh3",0)
#             dt_obj.ho3 = request.POST.get("ho3",0)

#             dt_obj.hg4 = request.POST.get("hg4",0)
#             dt_obj.hh4 = request.POST.get("hh4",0)
#             dt_obj.ho4 = request.POST.get("ho4",0)

#             dt_obj.hg5 = request.POST.get("hg5",0)
#             dt_obj.hh5 = request.POST.get("hh5",0)
#             dt_obj.ho5 = request.POST.get("ho5",0)

#             dt_obj.hg1_5 = request.POST.get("hg1_5",0)
#             dt_obj.hh1_5 = request.POST.get("hh1_5",0)
#             dt_obj.ht1_5 = request.POST.get("ht1_5",0)

#             dt_obj.hg6 = request.POST.get("hg6",0)
#             dt_obj.hh6 = request.POST.get("hh6",0)
#             dt_obj.ho6 = request.POST.get("ho6",0)

#             dt_obj.hg7 = request.POST.get("hg7",0)
#             dt_obj.hh7 = request.POST.get("hh7",0)
#             dt_obj.ho7 = request.POST.get("ho7",0)

#             dt_obj.hg6_7 = request.POST.get("hg6_7",0)
#             dt_obj.hh6_7 = request.POST.get("hh6_7",0)
#             dt_obj.ho6_7 = request.POST.get("ho6_7",0)

#             dt_obj.hg1_7 = request.POST.get("hg1_7",0)
#             dt_obj.hh1_7 = request.POST.get("hh1_7",0)
#             dt_obj.ho1_7 = request.POST.get("ho1_7",0)

#             # Third row for ಒಟ್ಟು (Total)
#             dt_obj.tg1 = request.POST.get("tg1",0)
#             dt_obj.th1 = request.POST.get("th1",0)
#             dt_obj.to1 = request.POST.get("to1",0)

#             dt_obj.tg2 = request.POST.get("tg2",0)
#             dt_obj.th2 = request.POST.get("th2",0)
#             dt_obj.to2 = request.POST.get("to2",0)

#             dt_obj.tg3 = request.POST.get("tg3",0)
#             dt_obj.th3 = request.POST.get("th3",0)
#             dt_obj.to3 = request.POST.get("to3",0)

#             dt_obj.tg4 = request.POST.get("tg4",0)
#             dt_obj.th4 = request.POST.get("th4",0)
#             dt_obj.to4 = request.POST.get("to4",0)

#             dt_obj.tg5 = request.POST.get("tg5",0)
#             dt_obj.th5 = request.POST.get("th5",0)
#             dt_obj.to5 = request.POST.get("to5",0)

#             dt_obj.tg1_5 = request.POST.get("tg1_5",0)
#             dt_obj.th1_5 = request.POST.get("th1_5",0)
#             dt_obj.tt1_5 = request.POST.get("tt1_5",0)

#             dt_obj.tg6 = request.POST.get("tg6",0)
#             dt_obj.th6 = request.POST.get("th6",0)
#             dt_obj.to6 = request.POST.get("to6",0)

#             dt_obj.tg7 = request.POST.get("tg7",0)
#             dt_obj.th7 = request.POST.get("th7",0)
#             dt_obj.to7 = request.POST.get("to7",0)

#             dt_obj.tg6_7 = request.POST.get("tg6_7",0)
#             dt_obj.th6_7 = request.POST.get("th6_7",0)
#             dt_obj.to6_7 = request.POST.get("to6_7",0)

#             dt_obj.tg1_7 = request.POST.get("tg1_7",0)
#             dt_obj.th1_7 = request.POST.get("th1_7",0)
#             dt_obj.to1_7 = request.POST.get("to1_7",0)

#             # Save the updated object
#             dt_obj.save()

#             # Show success message
#             messages.success(request, "Data updated successfully!")
#             return redirect("update_table")  # Redirect to the same page

#         except ValueError as ve:
#             # Handle invalid data
#             messages.error(request, f"Error: {ve}")
#             return redirect("update_table")
        
#         except Exception as e:
#             # Handle any other exceptions
#             messages.error(request, f"An error occurred: {str(e)}")
#             return redirect("update_table")

#     # Handle GET request (render data)
#     data = TableData.objects.all()
#     return render(request, "edit.html", {"data": data})


def get_int_value(post_data, key):
    return int(post_data.get(key, 0) or 0)

# def create_table(request):
    if request.method == "POST":
        try:
            # Extract and validate date
            date_str = request.POST.get("date", "")
            print(request.POST,"++++++++++++",date_str)
            if date_str:
                date_value = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
            else:
                date_value = datetime.datetime.now().date()
            
            # Create a new TableData instance
            new_entry = TableData(
                date=date_value,
                gg1=get_int_value(request.POST,"gg1"), 
                gh1=get_int_value(request.POST,"gh1"), 
                go1=get_int_value(request.POST,"go1"), 
                gg2=get_int_value(request.POST,"gg2"), 
                gh2=get_int_value(request.POST,"gh2"), 
                go2=get_int_value(request.POST,"go2"), 
                gg3=get_int_value(request.POST,"gg3"), 
                gh3=get_int_value(request.POST,"gh3"), 
                go3=get_int_value(request.POST,"go3"), 
                gg4=get_int_value(request.POST,"gg4"), 
                gh4=get_int_value(request.POST,"gh4"), 
                go4=get_int_value(request.POST,"go4"), 
                gg5=get_int_value(request.POST,"gg5"), 
                gh5=get_int_value(request.POST,"gh5"), 
                go5=get_int_value(request.POST,"go5"), 
                gg1_5=get_int_value(request.POST,"gg1_5"),
                gh1_5=get_int_value(request.POST,"gh1_5"),
                gt1_5=get_int_value(request.POST,"gt1_5"),
                gg6=get_int_value(request.POST,"gg6"), 
                gh6=get_int_value(request.POST,"gh6"), 
                go6=get_int_value(request.POST,"go6"), 
                gg7=get_int_value(request.POST,"gg7"), 
                gh7=get_int_value(request.POST,"gh7"), 
                go7=get_int_value(request.POST,"go7"), 
                gg6_7=get_int_value(request.POST,"gg6_7"),
                gh6_7=get_int_value(request.POST,"gh6_7"),
                go6_7=get_int_value(request.POST,"go6_7"),
                gg1_7=get_int_value(request.POST,"gg1_7"),
                gh1_7=get_int_value(request.POST,"gh1_7"),
                go1_7=get_int_value(request.POST,"go1_7"),
                hg1=get_int_value(request.POST,"hg1"), 
                hh1=get_int_value(request.POST,"hh1"), 
                ho1=get_int_value(request.POST,"ho1"), 
                hg2=get_int_value(request.POST,"hg2"), 
                hh2=get_int_value(request.POST,"hh2"), 
                ho2=get_int_value(request.POST,"ho2"), 
                hg3=get_int_value(request.POST,"hg3"), 
                hh3=get_int_value(request.POST,"hh3"), 
                ho3=get_int_value(request.POST,"ho3"), 
                hg4=get_int_value(request.POST,"hg4"), 
                hh4=get_int_value(request.POST,"hh4"), 
                ho4=get_int_value(request.POST,"ho4"), 
                hg5=get_int_value(request.POST,"hg5"), 
                hh5=get_int_value(request.POST,"hh5"), 
                ho5=get_int_value(request.POST,"ho5"), 
                hg1_5=get_int_value(request.POST,"hg1_5"),
                hh1_5=get_int_value(request.POST,"hh1_5"),
                ht1_5=get_int_value(request.POST,"ht1_5"),
                hg6=get_int_value(request.POST,"hg6"), 
                hh6=get_int_value(request.POST,"hh6"), 
                ho6=get_int_value(request.POST,"ho6"), 
                hg7=get_int_value(request.POST,"hg7"), 
                hh7=get_int_value(request.POST,"hh7"), 
                ho7=get_int_value(request.POST,"ho7"), 
                hg6_7=get_int_value(request.POST,"hg6_7"),
                hh6_7=get_int_value(request.POST,"hh6_7"),
                ho6_7=get_int_value(request.POST,"ho6_7"),
                hg1_7=get_int_value(request.POST,"hg1_7"),
                hh1_7=get_int_value(request.POST,"hh1_7"),
                ho1_7=get_int_value(request.POST,"ho1_7"),
                tg1=get_int_value(request.POST,"tg1"), 
                th1=get_int_value(request.POST,"th1"), 
                to1=get_int_value(request.POST,"to1"), 
                tg2=get_int_value(request.POST,"tg2"), 
                th2=get_int_value(request.POST,"th2"), 
                to2=get_int_value(request.POST,"to2"), 
                tg3=get_int_value(request.POST,"tg3"), 
                th3=get_int_value(request.POST,"th3"), 
                to3=get_int_value(request.POST,"to3"), 
                tg4=get_int_value(request.POST,"tg4"), 
                th4=get_int_value(request.POST,"th4"), 
                to4=get_int_value(request.POST,"to4"), 
                tg5=get_int_value(request.POST,"tg5"), 
                th5=get_int_value(request.POST,"th5"), 
                to5=get_int_value(request.POST,"to5"), 
                tg1_5=get_int_value(request.POST,"tg1_5"),
                th1_5=get_int_value(request.POST,"th1_5"),
                tt1_5=get_int_value(request.POST,"tt1_5"),
                tg6=get_int_value(request.POST,"tg6"), 
                th6=get_int_value(request.POST,"th6"), 
                to6=get_int_value(request.POST,"to6"), 
                tg7=get_int_value(request.POST,"tg7"), 
                th7=get_int_value(request.POST,"th7"), 
                to7=get_int_value(request.POST,"to7"), 
                tg6_7=get_int_value(request.POST,"tg6_7"),
                th6_7=get_int_value(request.POST,"th6_7"),
                to6_7=get_int_value(request.POST,"to6_7"),
                tg1_7=get_int_value(request.POST,"tg1_7"),
                th1_7=get_int_value(request.POST,"th1_7"),
                to1_7=get_int_value(request.POST,"to1_7")
            )
            new_entry.save()
            
            messages.success(request, "Data created successfully!")
            return redirect("/edit/")
        except Exception as e:
            print(e,"///////////////")
            messages.error(request, f"An error occurred: {str(e)}")
            return redirect("/edit/")
    
    return render(request, "edit.html")




# def generate_monthly_report(request):
    if request.method == 'POST':
        print()
        try:
            data = json.loads(request.body)  # Parse JSON data from request body
            year = int(data.get('year'))
            month = int(data.get('month'))
            print(year, month,"-----------")

            # Validate input
            if month < 1 or month > 12:
                return JsonResponse({"error": "Invalid month value"}, status=400)

            # Get month name (e.g., "January")
            month_name = calendar.month_name[month]

            # Fetch data for the given month and year
            table_data = TableData.objects.filter(date__year=year, date__month=month)

            # Render HTML template
            template = get_template('monthly_report.html')
            context = {
                'table_data': table_data,
                'year': year,
                'month_name': month_name
            }
            html_content = template.render(context)

            # Generate PDF
            pdf_file = HTML(string=html_content).write_pdf()

            # Return response as a downloadable PDF
            response = HttpResponse(pdf_file, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="{month_name}_{year}_report.pdf"'
            return response

        except (ValueError, TypeError, json.JSONDecodeError):
            return JsonResponse({"error": "Invalid request data"}, status=400)

    return JsonResponse({"error": "Only POST method allowed"}, status=405)
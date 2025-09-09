import tkinter as tk
import requests
from tkinter import messagebox
from PIL import Image,ImageTk
import ttkbootstrap

#Function to get weather information from Open weatherAPI
def get_weather(city):
    API_key="2433e6d73eb1fac38d86bd091c064c96"
    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}"
    res=requests.get(url)

    if res.status_code==404:
        messagebox.showerror("Error","City not Found")
        return None
    # Parse the response JSON to get Weather Information
    weather=res.json()
    icon_id=weather['weather'][0]['icon']
    temperature=weather['main']['temp']-273.15
    description=weather['weather'][0]['description']
    city=weather['name']
    country=weather['sys']['country']

    # Get the icon URL and return all weather information
    icon_url=f"https://openweathermap.org/img/wn/{icon_id}@2x.png"
    return (icon_url,temperature,description,city,country)

    
    
    

#Function to search weather for a city
def search():
    city=city_entry.get()
    result=get_weather(city)
    if result is None:
        return
    # If the city is found,unpack the weather information
    icon_url,temperature,description,city,country=result
    location_label.configure(text=f"{city}, {country}")

    # get the weather icon image from url and update icon
    image=Image.open(requests.get(icon_url,stream=True).raw)
    icon=ImageTk.PhotoImage(image)
    icon_label.configure(image=icon)
    icon_label.image=icon

    # Update the temperature and description labels
    temperature_label.configure(text=f"Temperature: {temperature:.2f}°C")
    description_label.configure(text=f"Description: {description}")
    

    



root=ttkbootstrap.Window(themename="morph")
root.title("Weather App")
root.geometry("400x400")

#entry widget to Enter city name
city_entry=ttkbootstrap.Entry(root,font="Helvetica,18")
city_entry.pack(pady=10)

#Button Widget to search for the Weather Information
search_button=ttkbootstrap.Button(root,text="Search",command=search,bootstyle="warning")
search_button.pack(pady=10)

#label widget to show the city/country name
location_label=tk.Label(root,font="Helvetica,25")
location_label.pack(pady=20)

#label Widget to weather icon
icon_label=tk.Label(root)
icon_label.pack()

#Label Widget to show the temperature
temperature_label=tk.Label(root,font="Helvetica,20")
temperature_label.pack()

#Label Widget to show the weather description
description_label=tk.Label(root,font="Helvetica,20")
description_label.pack()

root.mainloop()
                           

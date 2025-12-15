import flet as ft
import time

def function(page : ft.Page):
    page.window.width = 600
    page.window.height = 600
    top = ft.AppBar(leading= ft.Icon(ft.Icons.HOME, color = "white") ,actions = [ft.Container(ft.Icon(ft.Icons.MENU,color= "white"),padding=ft.Padding(right=20,left=None, top= None, bottom= None))], bgcolor= "#15FD66", title= ft.Text(value= "Chat Application", color= "white", weight= ft.FontWeight.BOLD), center_title= True)
    

    def iconclicked():
        
        if  defaulttext in middle.content.controls and thetextfield.value:
            middle.content.controls.remove(defaulttext)
            page.update()
            middle.content.controls.append(ft.Container(ft.Column(controls= [ ft.Text(thetextfield.value,size=15),ft.Row([ft.Text(value= time.strftime("%H:%M"))],alignment=ft.MainAxisAlignment.END)] ),width= 400, bgcolor="#15FD66",padding=10,border_radius=15 ) )
            page.update()

        elif defaulttext in middle.content.controls:
            middle.content.controls.remove(defaulttext)
            page.update()

        else:
            middle.content.controls.append(ft.Container(ft.Column(controls= [ ft.Text(thetextfield.value,size=15),ft.Row([ft.Text(value= time.strftime("%H:%M"))],alignment=ft.MainAxisAlignment.END)] ),width= 400, bgcolor="#15FD66",padding=10,border_radius=15 ) )
            page.update()




        
        




        
        
    defaulttext = ft.Container(ft.Text(value = "Nothin Here"), alignment= ft.alignment.center)
    middle = ft.Container(content= ft.Column(controls=[defaulttext],scroll=ft.ScrollMode.AUTO),expand= True)
    thetextfield = ft.TextField(hint_text= "Enter Text",max_lines= 3, width= 500,color= "white")
    theiconbutton = ft.IconButton(icon=ft.Icons.SEND, on_click= lambda _: iconclicked())
    bottom = ft.Container(
        content = ft.Row( controls= [thetextfield,theiconbutton]    ),
           
        image= ft.DecorationImage(
            src= "https://cdn.pixabay.com/photo/2020/02/03/00/12/fiber-4814456_1280.jpg",
            fit= ft.ImageFit.COVER
        ),
    
        
        )





    page.add(top,middle,bottom)
ft.app(function)

from textual.app import App
from textual.widgets import Static , Input 
from textual.containers import Horizontal

class HackerApp(App):

    CSS_PATH = "style.css"

    def on_mount(self):
        self.value = ""
        self.hestory = "[[ SYSTEM LOCKED ]]\n\nTarget: Breack ZEUS system\n\nAccess Level:0\n\n" \
            "Access is not enough... you must prove you deserve it \n\nStart by understanding the message\n" \
            "Encrypted message: Z => 1 | 21-5-21-19\n\nEvery system has a language... understand it to control it\n\nType help\n\n"
        self.num_mission = 1
        self.num_hint = 0
        self.conut_files = 0
        self.memory = 0 
        self.truth = False
        

    def compose(self):
        self.input = Input(placeholder="commands...")
       
        yield Static ("[[ SYSTEM LOCKED ]]\n\nTarget: Breack ZEUS system\n\nAccess Level:0\n\n" \
            "Access is not enough... you must prove you deserve it \n\nStart by understanding the message\n" \
            "Encrypted message: Z => 1 | 21-5-21-19\n\nEvery system has a language... understand it to control it\n\nType help\n\n ",id="hestory",markup=False)
        with Horizontal(id="input"):
            yield Static(">" ,id="prompet")
            yield self.input

    def _on_key(self, event):
        if event.key == "up":
            self.input.value = self.value
            self.input.cursor_position = len(self.value)

    

    def on_input_submitted(self,event):
        self.value = event.value.strip().lower()
        value_list = self.value.split(" ",1)





        if self.value == "clear":
            self.hestory = ""
            self.query_one("#hestory").update(self.hestory)

        elif self.value == "exit" :
            self.exit()
            return
        
        else:
            self.hestory += f"> {self.value} \n"
            self.hestory += "  unkown command here \n\n"
            self.query_one("#hestory").update(self.hestory)

        self.input.value = ""

HackerApp().run()








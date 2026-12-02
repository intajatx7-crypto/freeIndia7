from kivy.app import App
from kivy.uix.button import Button
class G(App):
    def build(self):
        return Button(text="Attack")
G().run()

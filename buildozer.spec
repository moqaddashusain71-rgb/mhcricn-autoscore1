from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock

scores = [
    "LIVE | IND vs AUS\nIND 12/0 (2.1 ov)\nMHCRICN",
    "LIVE | IND vs AUS\nIND 36/1 (5.0 ov)\nMHCRICN",
    "LIVE | IND vs AUS\nIND 78/2 (10.4 ov)\nMHCRICN",
    "LIVE | IND vs AUS\nIND 120/3 (15.2 ov)\nMHCRICN",
]

class ScoreApp(App):
    def build(self):
        self.i = 0
        layout = BoxLayout(orientation='vertical', padding=20)
        self.label = Label(
            text=scores[self.i],
            font_size='24sp',
            bold=True,
            halign='center',
            valign='middle'
        )
        self.label.bind(size=self.label.setter('text_size'))
        layout.add_widget(self.label)
        Clock.schedule_interval(self.update_score, 5)
        return layout

    def update_score(self, dt):
        self.i = (self.i + 1) % len(scores)
        self.label.text = scores[self.i]

ScoreApp().run()

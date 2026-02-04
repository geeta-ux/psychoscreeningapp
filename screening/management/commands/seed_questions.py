from django.core.management.base import BaseCommand
from screening.models import ScreeningQuestion, ScreeningChoice

class Command(BaseCommand):
    help = 'Populate the database with initial screening questions.'

    def handle(self, *args, **kwargs):
        data = [
            {
                'text': 'Over the past two weeks, how often have you felt little interest or pleasure in doing things?',
                'domain': 'mood',
                'choices': [('Not at all', 0), ('Several days', 1), ('More than half the days', 2), ('Nearly every day', 3)]
            },
            {
                'text': 'How often have you felt tense, nervous, or on edge?',
                'domain': 'anxiety',
                'choices': [('Rarely', 0), ('Occasionally', 1), ('Frequently', 2), ('Almost constantly', 3)]
            },
            {
                'text': 'When faced with stress, what happens most often?',
                'domain': 'anxiety',
                'choices': [('I stay calm and focused', 0), ('I feel uneasy but manage', 1), ('I feel overwhelmed', 2), ('I shut down or avoid the situation', 3)]
            },
            {
                'text': 'How would you describe your sleep recently?',
                'domain': 'sleep',
                'choices': [('Restful and consistent', 0), ('Slightly disturbed', 1), ('Frequently disrupted', 2), ('Very poor or irregular', 3)]
            },
            {
                'text': 'How easy is it for you to concentrate on tasks?',
                'domain': 'cognition',
                'choices': [('Very easy', 0), ('Slightly difficult', 1), ('Difficult most of the time', 2), ('Extremely difficult', 3)]
            },
            {
                'text': 'How often do you feel emotionally exhausted?',
                'domain': 'mood',
                'choices': [('Almost never', 0), ('Occasionally', 1), ('Often', 2), ('Almost every day', 3)]
            },
            {
                'text': 'How do you usually respond to strong emotions (anger, sadness, anxiety)?',
                'domain': 'regulation',
                'choices': [('I regulate them well', 0), ('I need some time but recover', 1), ('I feel emotionally overwhelmed', 2), ('I feel out of control', 3)]
            },
            {
                'text': 'How connected do you feel to people around you?',
                'domain': 'social',
                'choices': [('Very connected', 0), ('Somewhat connected', 1), ('Mostly disconnected', 2), ('Completely disconnected', 3)]
            },
            {
                'text': 'How confident do you feel in handling daily responsibilities?',
                'domain': 'function',
                'choices': [('Very confident', 0), ('Moderately confident', 1), ('Low confidence', 2), ('Not confident at all', 3)]
            },
            {
                'text': 'How long have these experiences been affecting you?',
                'domain': 'duration',
                'choices': [('Less than a week', 0), ('A few weeks', 1), ('Several months', 2), ('More than six months', 3)]
            },
        ]

        for i, item in enumerate(data):
            q, created = ScreeningQuestion.objects.get_or_create(
                text=item['text'],
                defaults={'domain': item['domain'], 'order': i+1}
            )
            if created:
                for c_text, c_score in item['choices']:
                    ScreeningChoice.objects.create(question=q, text=c_text, score=c_score)
                self.stdout.write(self.style.SUCCESS(f'Created question: {q.text[:30]}...'))
            else:
                self.stdout.write(self.style.WARNING(f'Question already exists: {q.text[:30]}...'))

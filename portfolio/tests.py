from django.test import TestCase

from .models import Skill, SkillCategory

# Create your tests here.


class HomeSkillsTests(TestCase):
    def test_homepage_renders_skills_once_under_their_category(self):
        category = SkillCategory.objects.create(name='Languages')
        Skill.objects.create(
            category=category,
            name='Python',
            proficiency=85,
        )

        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Languages')
        self.assertContains(response, 'Python')
        self.assertContains(response, '85%')
        self.assertContains(response, 'class="skill-item"', count=1)
        self.assertEqual(
            response.content.decode().count(
                'class="skill-bar__fill" style="width: 85%;"'
            ),
            1,
        )

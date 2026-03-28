"""
Management command: python manage.py seed_data
Seeds the database with initial categories, skills, locations, industries, FAQs, and a demo superuser.
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed initial data for JobPortal'

    def handle(self, *args, **kwargs):
        self.seed_industries()
        self.seed_categories()
        self.seed_skills()
        self.seed_locations()
        self.seed_faqs()
        self.seed_superuser()
        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))

    def seed_industries(self):
        from companies.models import Industry
        industries = [
            'Information Technology', 'Finance & Banking', 'Healthcare',
            'Education', 'Marketing & Advertising', 'Engineering',
            'Retail & E-commerce', 'Manufacturing', 'Media & Entertainment',
            'Real Estate', 'Telecommunications', 'Logistics & Supply Chain',
        ]
        for name in industries:
            Industry.objects.get_or_create(name=name)
        self.stdout.write(f'  ✓ {len(industries)} industries created')

    def seed_categories(self):
        from jobs.models import JobCategory
        categories = [
            ('Software Development', 'fas fa-code'),
            ('Design & Creative', 'fas fa-paint-brush'),
            ('Marketing & SEO', 'fas fa-bullhorn'),
            ('Sales & Business Dev', 'fas fa-handshake'),
            ('Finance & Accounting', 'fas fa-chart-line'),
            ('Human Resources', 'fas fa-users'),
            ('Customer Support', 'fas fa-headset'),
            ('Data Science & AI', 'fas fa-brain'),
            ('Project Management', 'fas fa-tasks'),
            ('Content Writing', 'fas fa-pen'),
            ('Engineering', 'fas fa-cogs'),
            ('Education & Training', 'fas fa-graduation-cap'),
        ]
        for name, icon in categories:
            JobCategory.objects.get_or_create(name=name, defaults={'icon': icon})
        self.stdout.write(f'  ✓ {len(categories)} job categories created')

    def seed_skills(self):
        from accounts.models import Skill
        skills = [
            'Python', 'Django', 'JavaScript', 'React', 'Vue.js', 'Node.js',
            'PHP', 'Laravel', 'Java', 'Spring Boot', 'C#', '.NET',
            'SQL', 'PostgreSQL', 'MySQL', 'MongoDB', 'Redis',
            'Docker', 'Kubernetes', 'AWS', 'GCP', 'Azure',
            'Git', 'Linux', 'REST APIs', 'GraphQL',
            'Figma', 'Adobe XD', 'Photoshop', 'Illustrator',
            'SEO', 'Google Ads', 'Social Media Marketing', 'Content Writing',
            'Excel', 'Power BI', 'Tableau', 'Data Analysis',
            'Project Management', 'Agile', 'Scrum', 'JIRA',
            'Communication', 'Leadership', 'Problem Solving', 'Teamwork',
        ]
        for name in skills:
            Skill.objects.get_or_create(name=name)
        self.stdout.write(f'  ✓ {len(skills)} skills created')

    def seed_locations(self):
        from jobs.models import JobLocation
        locations = [
            ('Karachi', 'Sindh', 'Pakistan'),
            ('Lahore', 'Punjab', 'Pakistan'),
            ('Islamabad', 'ICT', 'Pakistan'),
            ('Rawalpindi', 'Punjab', 'Pakistan'),
            ('Faisalabad', 'Punjab', 'Pakistan'),
            ('Peshawar', 'KPK', 'Pakistan'),
            ('Quetta', 'Balochistan', 'Pakistan'),
            ('Multan', 'Punjab', 'Pakistan'),
            ('Dubai', '', 'UAE'),
            ('London', 'England', 'UK'),
            ('New York', 'NY', 'USA'),
            ('Remote', '', 'Global'),
        ]
        for city, state, country in locations:
            JobLocation.objects.get_or_create(city=city, country=country, defaults={'state': state})
        self.stdout.write(f'  ✓ {len(locations)} locations created')

    def seed_faqs(self):
        from core.models import FAQ
        faqs = [
            ('How do I create an account?', 'Click Sign Up at the top right. Choose your role (Candidate or Employer) and fill in your details. It\'s completely free!', 'General', 1),
            ('Is JobPortal free for candidates?', 'Yes! JobPortal is completely free for candidates. Create your profile, upload your resume, and apply to unlimited jobs at no cost.', 'Candidates', 2),
            ('How do I apply for a job?', 'Browse jobs, click on a job you like, then click "Apply Now". You can submit your saved resume or upload a new one along with a cover letter.', 'Candidates', 3),
            ('How do I post a job as an employer?', 'Register as an Employer, create your company profile, then click "Post Job" in your dashboard. Fill in the job details and publish!', 'Employers', 4),
            ('How long does a job posting stay active?', 'Job postings are active until the application deadline you set, or until you manually close the posting from your dashboard.', 'Employers', 5),
            ('Can I edit my job posting after publishing?', 'Yes! Go to your Employer Dashboard, find the job, and click the Edit button. You can update any details at any time.', 'Employers', 6),
            ('How do I track my applications?', 'Go to your Candidate Dashboard and click "My Applications". You\'ll see the status of each application updated in real time.', 'Candidates', 7),
            ('How can I contact an employer?', 'Applications are submitted through the platform. The employer will contact you directly via the email you registered with if they are interested.', 'General', 8),
        ]
        for question, answer, category, order in faqs:
            FAQ.objects.get_or_create(question=question, defaults={
                'answer': answer, 'category': category, 'order': order
            })
        self.stdout.write(f'  ✓ {len(faqs)} FAQs created')

    def seed_superuser(self):
        if not User.objects.filter(email='admin@jobportal.com').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@jobportal.com',
                password='admin123',
                first_name='Admin',
                last_name='User',
            )
            self.stdout.write('  ✓ Superuser created: admin@jobportal.com / admin123')
        else:
            self.stdout.write('  ℹ Superuser already exists')

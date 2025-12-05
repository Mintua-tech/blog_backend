from django.db import models
from django.conf import settings # Use settings.AUTH_USER_MODEL for real projects
from django.utils import timezone

# --- Simplified User Model for Assessment ---
class Country(models.Model):
    """Represents a country for grouping."""
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name

class User(models.Model):
    """Represents a Blog author."""
    username = models.CharField(max_length=150, unique=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, null=True, related_name='users')
    
    def __str__(self):
        return self.username

class Blog(models.Model):
    """Represents a blog post."""
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blogs')
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

class BlogView(models.Model):
    """Represents a single view event for a blog."""
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='views')
    viewed_at = models.DateTimeField(default=timezone.now)
    # Storing the viewer's ID (anonymous or registered) would be typical,
    # but for simplicity, we only track the time and blog link here.
    
    class Meta:
        ordering = ['-viewed_at']
        
    def __str__(self):
        return f"View of {self.blog.title} at {self.viewed_at.isoformat()}"

# Note on N+1 Prevention: The lookups on 'BlogView' will use 'select_related' 
# to fetch 'Blog' and 'Blog__author' (and 'Blog__author__country') efficiently.
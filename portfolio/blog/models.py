from django.db import models

#======================================================================
class SocialMedia(models.Model):
    title=models.CharField(max_length=50,verbose_name='نام شبکه اجتماعی')
    link=models.URLField(verbose_name='لینک')
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name='شبکه اجتماعی'
        verbose_name_plural='شبکه های اجتماعی'
#======================================================================
class Author(models.Model):
    first_name=models.CharField(max_length=50,verbose_name='نام')
    last_name=models.CharField(max_length=50,verbose_name='نام خانوادگی')
    slug=models.SlugField(max_length=50, verbose_name='اسلاگ', unique=True)
    bio=models.TextField(verbose_name='درباره نویسنده')
    profile_image=models.ImageField(upload_to='images/author',verbose_name='عکس پروفایل')
    email=models.EmailField(verbose_name='ایمیل')
    website=models.URLField(verbose_name='وبسایت')
    social_media=models.ManyToManyField(SocialMedia, verbose_name='شبکه‌های اجتماعی', related_name='authors', blank=True)
    
    def __str__(self):
        return f'{self.first_name} - {self.last_name}'
    
    class Meta:
        verbose_name='نویسنده'
        verbose_name_plural='نویسنده ها'
#======================================================================
class Blog(models.Model):
    author=models.ForeignKey(Author,on_delete=models.CASCADE,related_name='blogs',verbose_name='نویسنده')
    title=models.CharField(max_length=200,verbose_name="عنوان")
    slug=models.SlugField(max_length=50, verbose_name='اسلاگ', unique=True)
    summary=models.TextField(verbose_name='خلاصه توضیحات')
    content=models.TextField(verbose_name='محتوا')
    cover_image=models.ImageField(upload_to='images/blog',verbose_name='عکس کاور مقاله')
    created_at=models.DateTimeField(auto_now_add=True,verbose_name='تاریخ ثبت')
    updated_at=models.DateTimeField(auto_now=True,verbose_name='تاریخ آپدیت')
    published=models.BooleanField(default=False,verbose_name='انتشار')
    views=models.PositiveIntegerField(default=0,verbose_name='تعداد بازدید')
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name='مقاله'
        verbose_name_plural='مقاله ها'
#======================================================================
class Score(models.Model):
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,verbose_name='بلاگ',related_name='score')
    value=models.PositiveSmallIntegerField(default=0,verbose_name="تعداد امتیاز")
    ip_address=models.GenericIPAddressField(verbose_name="آی‌پی کاربر")
    
    @property
    def average_score(self):
        scores = self.score.all()
        if scores:
            return sum(s.value for s in scores) / scores.count()
        return 0

    def __str__(self):
        return f'{self.blog} - {self.value}'
    
    class Meta:
        verbose_name='امتیاز'
        verbose_name_plural='امتیازات'
#======================================================================
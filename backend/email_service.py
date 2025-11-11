"""
Email Notification Service
DEMO MODE - Prints emails to console instead of sending
"""
from datetime import datetime, timezone
from typing import Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmailService:
    """Email service for notifications"""
    
    def __init__(self, demo_mode=True):
        self.demo_mode = demo_mode
        logger.info(f"📧 Email Service initialized (Demo Mode: {demo_mode})")
    
    def send_email(self, to_email: str, subject: str, body: str) -> bool:
        """Send email (or print in demo mode)"""
        if self.demo_mode:
            logger.info("=" * 70)
            logger.info("📧 EMAIL (DEMO MODE - NOT SENT)")
            logger.info("=" * 70)
            logger.info(f"To: {to_email}")
            logger.info(f"Subject: {subject}")
            logger.info(f"Body:\n{body}")
            logger.info("=" * 70)
            return True
        else:
            # TODO: Implement real email sending with SendGrid/SMTP
            logger.warning("Real email sending not implemented yet")
            return False
    
    def send_absence_notification(
        self,
        parent_email: str,
        parent_name: str,
        student_name: str,
        date: str,
        marked_by: str
    ) -> bool:
        """Send notification when student is absent"""
        
        subject = f"⚠️ Njoftim Mungesë - {student_name}"
        
        body = f"""
Përshëndetje {parent_name},

Ju njoftojmë se fëmija juaj {student_name} mungoi në shkollë në datën {date}.

Detajet:
- Data: {date}
- Statusi: Mungoi (pa justifikim)
- Shënuar nga: {marked_by}

Nëse kjo mungësë është e justifikuar, ju lutemi kontaktoni mësuesin/en.

Për më shumë detaje, mund të hyni në platformën ALBOT EDU dhe të shikoni dashboard-in tuaj.

---
Nëse keni pyetje, ju lutemi na kontaktoni.

Me respekt,
Platforma ALBOT EDU
"""
        
        return self.send_email(parent_email, subject, body)
    
    def send_low_grade_notification(
        self,
        parent_email: str,
        parent_name: str,
        student_name: str,
        subject_name: str,
        grade_value: int,
        date: str,
        description: Optional[str] = None
    ) -> bool:
        """Send notification for low grades (1 or 2)"""
        
        subject = f"📉 Njoftim Notë - {student_name} - {subject_name}"
        
        grade_text = "1 (Dobët)" if grade_value == 1 else "2 (E pamjaftueshme)"
        
        body = f"""
Përshëndetje {parent_name},

Ju njoftojmë se fëmija juaj {student_name} ka marrë një notë të ulët në lëndën {subject_name}.

Detajet:
- Lënda: {subject_name}
- Nota: {grade_text}
- Data: {date}
{f'- Përshkrimi: {description}' if description else ''}

Rekomandohet të kontaktoni mësuesin/en për të diskutuar mënyrat e përmirësimit të performancës.

Për më shumë detaje dhe historikun e plotë të notave, mund të hyni në platformën ALBOT EDU.

---
Me respekt,
Platforma ALBOT EDU
"""
        
        return self.send_email(parent_email, subject, body)
    
    def send_weekly_summary(
        self,
        parent_email: str,
        parent_name: str,
        student_name: str,
        week_data: dict
    ) -> bool:
        """Send weekly summary to parents"""
        
        subject = f"📊 Përmbledhje Javore - {student_name}"
        
        # Format data
        total_days = week_data.get('total_days', 0)
        present_days = week_data.get('present', 0)
        absent_days = week_data.get('absent', 0)
        late_days = week_data.get('late', 0)
        
        new_grades = week_data.get('new_grades', [])
        average = week_data.get('average', 0)
        
        grades_text = "\n".join([
            f"  • {g.get('subject_name')}: Nota {g.get('grade_value')} ({g.get('date')})"
            for g in new_grades
        ]) if new_grades else "  • Nuk ka nota të reja këtë javë"
        
        body = f"""
Përshëndetje {parent_name},

Këtu është përmbledhja javore për fëmijën tuaj {student_name}:

📅 MUNGESAT (këtë javë):
- Prezent: {present_days}/{total_days} ditë
- Mungoi: {absent_days} ditë
- Me vonesë: {late_days} ditë

📝 NOTAT E REJA:
{grades_text}

📊 MESATARJA TOTALE: {average}

{'🎉 Performancë e shkëlqyer! Vazhdoni kështu!' if average >= 4 else '💪 Këshillojmë më shumë praktikë dhe studim.'}

Për detaje të plota, hyni në platformën ALBOT EDU dhe shikoni dashboard-in tuaj.

---
Kjo është një përmbledhje automatike javore.

Me respekt,
Platforma ALBOT EDU
"""
        
        return self.send_email(parent_email, subject, body)


# Global instance
email_service = EmailService(demo_mode=True)

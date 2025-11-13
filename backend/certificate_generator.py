"""Certificate Generator for Quiz Completion

Generates professional PDF certificates with Albanian text support.
"""
from fpdf import FPDF
from datetime import datetime
from pathlib import Path
from typing import Optional, Union
import logging

logger = logging.getLogger(__name__)

class CertificateGenerator:
    """Generates professional PDF certificates for quiz completion"""
    
    def __init__(self, fonts_path: str = "fonts"):
        """Initialize the certificate generator with font paths"""
        self.fonts_path = Path(fonts_path)
        self.page_width = 297  # A4 width in mm
        self.page_height = 210  # A4 height in mm (landscape)
        self.margin = 20
        
    def _register_fonts(self, pdf: FPDF) -> None:
        """Register Unicode fonts for Albanian text support"""
        try:
            pdf.add_font(
                "DejaVu",
                "",
                str(self.fonts_path / "DejaVuSans.ttf"),
                uni=True
            )
            pdf.add_font(
                "DejaVu",
                "B",
                str(self.fonts_path / "DejaVuSans-Bold.ttf"),
                uni=True
            )
            pdf.add_font(
                "DejaVu",
                "I",
                str(self.fonts_path / "DejaVuSans-Oblique.ttf"),
                uni=True
            )
        except Exception as e:
            logger.error(f"Failed to register fonts: {str(e)}")
            raise ValueError(f"Failed to register fonts: {str(e)}")
    
    def _add_decorative_border(self, pdf: FPDF) -> None:
        """Add elegant border to certificate"""
        # Outer border
        pdf.set_line_width(0.5)
        pdf.set_draw_color(25, 118, 210)  # Professional blue
        pdf.rect(
            self.margin,
            self.margin,
            self.page_width - 2 * self.margin,
            self.page_height - 2 * self.margin
        )
        
        # Inner decorative border
        inner_margin = self.margin + 3
        pdf.set_line_width(0.2)
        pdf.set_draw_color(176, 190, 197)  # Light gray
        pdf.rect(
            inner_margin,
            inner_margin,
            self.page_width - 2 * inner_margin,
            self.page_height - 2 * inner_margin
        )
    
    def _add_header(self, pdf: FPDF, organization_name: str) -> None:
        """Add header section with organization name"""
        pdf.set_font("DejaVu", "B", 28)
        pdf.set_text_color(25, 118, 210)
        pdf.set_y(35)
        
        # Organization name
        pdf.cell(
            0,
            15,
            organization_name,
            ln=True,
            align="C"
        )
        
        # "Certificate of Completion" text
        pdf.set_font("DejaVu", "B", 22)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(0, 12, "Certifikatë e Përfundimit", ln=True, align="C")
    
    def _add_certificate_content(
        self,
        pdf: FPDF,
        student_name: str,
        quiz_title: str,
        score: float,
        completion_date: datetime
    ) -> None:
        """Add main certificate content"""
        # Move to content section
        pdf.set_y(pdf.y + 12)
        
        # Recognition text
        pdf.set_font("DejaVu", "", 12)
        pdf.set_text_color(80, 80, 80)
        recognition_text = "Kjo është për të certifikuar se"
        pdf.cell(0, 10, recognition_text, ln=True, align="C")
        
        # Student name - highlighted
        pdf.set_font("DejaVu", "B", 20)
        pdf.set_text_color(25, 118, 210)
        pdf.cell(0, 12, student_name, ln=True, align="C")
        
        # Achievement text
        pdf.set_font("DejaVu", "", 12)
        pdf.set_text_color(80, 80, 80)
        achievement_text = "ka përfunduar me sukses provimin:"
        pdf.cell(0, 10, achievement_text, ln=True, align="C")
        
        # Quiz title - highlighted
        pdf.set_font("DejaVu", "B", 16)
        pdf.set_text_color(25, 118, 210)
        pdf.multi_cell(0, 10, quiz_title, align="C")
        
        # Score section
        pdf.set_y(pdf.y + 8)
        pdf.set_font("DejaVu", "B", 14)
        pdf.set_text_color(46, 125, 50)  # Green for score
        
        score_text = f"Rezultati: {score:.1f}%"
        pdf.cell(0, 10, score_text, ln=True, align="C")
        
        # Date information
        pdf.set_y(pdf.y + 5)
        pdf.set_font("DejaVu", "", 11)
        pdf.set_text_color(80, 80, 80)
        
        # Format date in Albanian
        months_sq = [
            "janar", "shkurt", "mars", "prill", "maj", "qershor",
            "korrik", "gusht", "shtator", "tetor", "nëntor", "dhjetor"
        ]
        date_str = f"{completion_date.day} {months_sq[completion_date.month - 1]} {completion_date.year}"
        date_text = f"Përfunduar më: {date_str}"
        pdf.cell(0, 8, date_text, ln=True, align="C")
        
        # Celebration message
        pdf.set_y(pdf.y + 8)
        pdf.set_font("DejaVu", "I", 10)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(0, 6, "🎉 Urime për përfundimin e suksesshëm! 🎉", ln=True, align="C")
    
    def generate_certificate_to_bytes(
        self,
        student_name: str,
        quiz_title: str,
        score: float,
        organization_name: str = "ALBOT EDU",
        completion_date: Optional[datetime] = None
    ) -> bytes:
        """
        Generate a PDF certificate and return as bytes
        
        Args:
            student_name: Name of the student
            quiz_title: Title of the completed quiz
            score: Numerical score achieved (0-100)
            organization_name: Name of the organization
            completion_date: Date of completion (defaults to now)
        
        Returns:
            PDF bytes
        """
        if completion_date is None:
            completion_date = datetime.now()
        
        try:
            pdf = FPDF(orientation="L", unit="mm", format="A4")
            pdf.add_page()
            
            # Register fonts
            self._register_fonts(pdf)
            
            # Set margins
            pdf.set_margins(self.margin, self.margin, self.margin)
            
            # Add decorative elements
            self._add_decorative_border(pdf)
            
            # Add content
            self._add_header(pdf, organization_name)
            self._add_certificate_content(
                pdf,
                student_name,
                quiz_title,
                score,
                completion_date
            )
            
            # Return PDF as bytes
            return bytes(pdf.output())
        
        except Exception as e:
            logger.error(f"Certificate generation failed: {str(e)}")
            raise

"""
UI/UX Professional Analysis Tool
Analyzes UI/UX design metrics, accessibility, performance, and user experience patterns
"""

import json
import statistics
from dataclasses import dataclass
from typing import List, Dict, Any, Tuple
from enum import Enum
from datetime import datetime
import math


class DesignPrinciple(Enum):
    """Core design principles"""
    CONSISTENCY = "Consistency"
    ACCESSIBILITY = "Accessibility"
    VISUAL_HIERARCHY = "Visual Hierarchy"
    AFFORDANCE = "Affordance"
    FEEDBACK = "Feedback"
    CONSTRAINTS = "Constraints"
    RECOGNITION = "Recognition"
    FLEXIBILITY = "Flexibility"


class AccessibilityLevel(Enum):
    """WCAG Accessibility Levels"""
    A = "Level A"
    AA = "Level AA"
    AAA = "Level AAA"


@dataclass
class ColorAnalysis:
    """Analyzes color usage in UI design"""
    primary_color: str
    secondary_colors: List[str]
    contrast_ratio: float
    color_harmony: str
    wcag_compliance: AccessibilityLevel
    
    def analyze(self) -> Dict[str, Any]:
        """Analyze color scheme"""
        return {
            "primary": self.primary_color,
            "secondary": self.secondary_colors,
            "contrast_ratio": self.contrast_ratio,
            "harmony": self.color_harmony,
            "wcag_level": self.wcag_compliance.value,
            "accessible": self.contrast_ratio >= 4.5
        }


@dataclass
class TypographyAnalysis:
    """Analyzes typography and readability"""
    primary_font: str
    font_sizes: Dict[str, int]
    line_height_ratio: float
    letter_spacing: float
    max_line_length: int
    readability_score: float
    
    def calculate_readability(self) -> float:
        """Calculate readability score (0-100)"""
        factors = []
        
        # Line length factor (45-75 characters optimal)
        if 45 <= self.max_line_length <= 75:
            factors.append(100)
        elif 35 <= self.max_line_length <= 85:
            factors.append(80)
        else:
            factors.append(50)
        
        # Line height factor (1.5-1.8 optimal)
        if 1.5 <= self.line_height_ratio <= 1.8:
            factors.append(100)
        elif 1.4 <= self.line_height_ratio <= 2.0:
            factors.append(85)
        else:
            factors.append(60)
        
        # Letter spacing factor
        if 0.5 <= self.letter_spacing <= 2:
            factors.append(90)
        else:
            factors.append(70)
        
        return round(statistics.mean(factors), 2)


@dataclass
class UserExperienceMetrics:
    """Comprehensive UX metrics"""
    task_completion_rate: float  # 0-100%
    time_on_task: float  # seconds
    error_rate: float  # percentage
    satisfaction_score: float  # 1-5 scale
    nps_score: float  # -100 to 100
    time_to_learn: float  # minutes
    learnability_score: float  # 0-100
    
    def calculate_usability_score(self) -> float:
        """Calculate overall usability score (0-100)"""
        normalized = {
            "completion": self.task_completion_rate,
            "satisfaction": (self.satisfaction_score / 5) * 100,
            "nps": (self.nps_score + 100) / 2,
            "learnability": self.learnability_score,
        }
        return round(statistics.mean(normalized.values()), 2)
    
    def get_performance_rating(self) -> str:
        """Get performance rating"""
        score = self.calculate_usability_score()
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Fair"
        else:
            return "Poor"


@dataclass
class ResponsiveDesignAnalysis:
    """Analyzes responsive design implementation"""
    breakpoints: Dict[str, int]  # device_type: width
    mobile_first: bool
    touch_target_size: int  # minimum pixels (48px recommended)
    image_optimization: bool
    viewport_configuration: bool
    
    def validate(self) -> Dict[str, Any]:
        """Validate responsive design standards"""
        return {
            "breakpoints": self.breakpoints,
            "mobile_first_approach": self.mobile_first,
            "touch_targets_optimal": self.touch_target_size >= 48,
            "touch_target_size_px": self.touch_target_size,
            "images_optimized": self.image_optimization,
            "viewport_configured": self.viewport_configuration,
            "responsive_score": self._calculate_score()
        }
    
    def _calculate_score(self) -> float:
        """Calculate responsive design score"""
        score = 0
        score += 20 if self.mobile_first else 10
        score += 20 if self.touch_target_size >= 48 else 10
        score += 20 if self.image_optimization else 10
        score += 20 if self.viewport_configuration else 10
        score += 20 if len(self.breakpoints) >= 3 else 15
        return score


@dataclass
class AccessibilityAnalysis:
    """Comprehensive accessibility analysis"""
    wcag_level: AccessibilityLevel
    keyboard_navigable: bool
    screen_reader_compatible: bool
    focus_indicators: bool
    alt_text_coverage: float  # percentage
    aria_labels_used: bool
    color_contrast_compliant: bool
    motion_preferences_respected: bool
    language_specified: bool
    
    def calculate_accessibility_score(self) -> float:
        """Calculate overall accessibility score (0-100)"""
        checks = [
            self.keyboard_navigable,
            self.screen_reader_compatible,
            self.focus_indicators,
            self.aria_labels_used,
            self.color_contrast_compliant,
            self.motion_preferences_respected,
            self.language_specified,
        ]
        
        base_score = (sum(checks) / len(checks)) * 70
        contrast_bonus = 15 if self.color_contrast_compliant else 0
        wcag_bonus = 15 if self.wcag_level == AccessibilityLevel.AAA else 10 if self.wcag_level == AccessibilityLevel.AA else 5
        
        return round(base_score + contrast_bonus + wcag_bonus, 2)
    
    def get_accessibility_rating(self) -> str:
        """Get accessibility rating"""
        score = self.calculate_accessibility_score()
        if score >= 85:
            return "Excellent"
        elif score >= 70:
            return "Good"
        elif score >= 50:
            return "Fair"
        else:
            return "Poor"


@dataclass
class PerformanceMetrics:
    """Page/App performance metrics"""
    page_load_time: float  # milliseconds
    first_contentful_paint: float  # milliseconds
    largest_contentful_paint: float  # milliseconds
    cumulative_layout_shift: float  # 0-1 score
    first_input_delay: float  # milliseconds
    total_blocking_time: float  # milliseconds
    
    def calculate_performance_score(self) -> float:
        """Calculate performance score based on Web Vitals (0-100)"""
        score = 100
        
        # FCP scoring
        if self.first_contentful_paint > 3000:
            score -= 40
        elif self.first_contentful_paint > 1800:
            score -= 20
        
        # LCP scoring
        if self.largest_contentful_paint > 4000:
            score -= 40
        elif self.largest_contentful_paint > 2500:
            score -= 20
        
        # CLS scoring
        if self.cumulative_layout_shift > 0.25:
            score -= 30
        elif self.cumulative_layout_shift > 0.1:
            score -= 15
        
        # FID scoring
        if self.first_input_delay > 300:
            score -= 20
        elif self.first_input_delay > 100:
            score -= 10
        
        return max(0, round(score, 2))
    
    def get_performance_rating(self) -> str:
        """Get performance rating"""
        score = self.calculate_performance_score()
        if score >= 90:
            return "Excellent"
        elif score >= 70:
            return "Good"
        elif score >= 50:
            return "Fair"
        else:
            return "Poor"


class UIUXAnalyzer:
    """Main analyzer class for comprehensive UI/UX analysis"""
    
    def __init__(self):
        self.design_principles = DesignPrinciple
        self.analyses = {}
    
    def analyze_design_principles(self, design_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze adherence to design principles"""
        results = {}
        
        for principle in self.design_principles:
            adherence_score = design_data.get(principle.name, {}).get("score", 0)
            implementation = design_data.get(principle.name, {}).get("implementation", "Not assessed")
            
            results[principle.value] = {
                "score": adherence_score,
                "implementation": implementation,
                "status": self._get_status(adherence_score)
            }
        
        return results
    
    def analyze_complete_ux_profile(
        self,
        ux_metrics: UserExperienceMetrics,
        accessibility: AccessibilityAnalysis,
        performance: PerformanceMetrics,
        responsive: ResponsiveDesignAnalysis,
        typography: TypographyAnalysis
    ) -> Dict[str, Any]:
        """Create comprehensive UX profile"""
        
        return {
            "timestamp": datetime.now().isoformat(),
            "usability": {
                "score": ux_metrics.calculate_usability_score(),
                "rating": ux_metrics.get_performance_rating(),
                "metrics": {
                    "task_completion_rate": ux_metrics.task_completion_rate,
                    "satisfaction_score": ux_metrics.satisfaction_score,
                    "nps_score": ux_metrics.nps_score,
                    "learnability": ux_metrics.learnability_score,
                }
            },
            "accessibility": {
                "score": accessibility.calculate_accessibility_score(),
                "rating": accessibility.get_accessibility_rating(),
                "wcag_level": accessibility.wcag_level.value,
                "checklist": {
                    "keyboard_navigable": accessibility.keyboard_navigable,
                    "screen_reader_compatible": accessibility.screen_reader_compatible,
                    "focus_indicators": accessibility.focus_indicators,
                    "alt_text_coverage": accessibility.alt_text_coverage,
                    "color_contrast_compliant": accessibility.color_contrast_compliant,
                }
            },
            "performance": {
                "score": performance.calculate_performance_score(),
                "rating": performance.get_performance_rating(),
                "core_web_vitals": {
                    "fcp_ms": performance.first_contentful_paint,
                    "lcp_ms": performance.largest_contentful_paint,
                    "cls": performance.cumulative_layout_shift,
                    "fid_ms": performance.first_input_delay,
                }
            },
            "responsive_design": responsive.validate(),
            "typography": {
                "readability_score": typography.calculate_readability(),
                "primary_font": typography.primary_font,
                "line_height_ratio": typography.line_height_ratio,
            },
            "overall_score": self._calculate_overall_score(
                ux_metrics.calculate_usability_score(),
                accessibility.calculate_accessibility_score(),
                performance.calculate_performance_score()
            )
        }
    
    def generate_professional_report(self, analysis: Dict[str, Any]) -> str:
        """Generate professional report for stakeholders"""
        report = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                   UI/UX PROFESSIONAL ANALYSIS REPORT                         ║
║                          Generated: {analysis['timestamp']}                       ║
╚══════════════════════════════════════════════════════════════════════════════╝

📊 OVERALL ASSESSMENT
{'─' * 80}
Overall Score: {analysis['overall_score']}/100
Status: {self._get_rating_emoji(analysis['overall_score'])} {self._get_rating_text(analysis['overall_score'])}

🎯 USABILITY ANALYSIS
{'─' * 80}
Score: {analysis['usability']['score']}/100
Rating: {analysis['usability']['rating']}

Key Metrics:
  • Task Completion Rate: {analysis['usability']['metrics']['task_completion_rate']}%
  • User Satisfaction: {analysis['usability']['metrics']['satisfaction_score']}/5
  • Net Promoter Score (NPS): {analysis['usability']['metrics']['nps_score']}
  • Learnability Score: {analysis['usability']['metrics']['learnability']}%

♿ ACCESSIBILITY ANALYSIS
{'─' * 80}
Score: {analysis['accessibility']['score']}/100
Rating: {analysis['accessibility']['rating']}
WCAG Compliance: {analysis['accessibility']['wcag_level']}

Compliance Checklist:
  ✓ Keyboard Navigation: {'✅' if analysis['accessibility']['checklist']['keyboard_navigable'] else '❌'}
  ✓ Screen Reader Compatible: {'✅' if analysis['accessibility']['checklist']['screen_reader_compatible'] else '❌'}
  ✓ Focus Indicators: {'✅' if analysis['accessibility']['checklist']['focus_indicators'] else '❌'}
  ✓ Alt Text Coverage: {analysis['accessibility']['checklist']['alt_text_coverage']}%
  ✓ Color Contrast: {'✅' if analysis['accessibility']['checklist']['color_contrast_compliant'] else '❌'}

⚡ PERFORMANCE ANALYSIS
{'─' * 80}
Score: {analysis['performance']['score']}/100
Rating: {analysis['performance']['rating']}

Core Web Vitals:
  • First Contentful Paint (FCP): {analysis['performance']['core_web_vitals']['fcp_ms']}ms
  • Largest Contentful Paint (LCP): {analysis['performance']['core_web_vitals']['lcp_ms']}ms
  • Cumulative Layout Shift (CLS): {analysis['performance']['core_web_vitals']['cls']}
  • First Input Delay (FID): {analysis['performance']['core_web_vitals']['fid_ms']}ms

📱 RESPONSIVE DESIGN
{'─' * 80}
Mobile-First Approach: {'✅' if analysis['responsive_design']['mobile_first_approach'] else '❌'}
Touch Targets Optimal (≥48px): {'✅' if analysis['responsive_design']['touch_targets_optimal'] else '❌'}
Images Optimized: {'✅' if analysis['responsive_design']['images_optimized'] else '❌'}

Breakpoints Configured:
"""
        for device, width in analysis['responsive_design']['breakpoints'].items():
            report += f"  • {device}: {width}px\n"
        
        report += f"""
🔤 TYPOGRAPHY
{'─' * 80}
Readability Score: {analysis['typography']['readability_score']}/100
Primary Font: {analysis['typography']['primary_font']}
Line Height Ratio: {analysis['typography']['line_height_ratio']}

{'═' * 80}
End of Report
"""
        return report
    
    @staticmethod
    def _calculate_overall_score(usability: float, accessibility: float, performance: float) -> float:
        """Calculate weighted overall score"""
        weights = {
            "usability": 0.4,
            "accessibility": 0.35,
            "performance": 0.25
        }
        
        overall = (
            usability * weights["usability"] +
            accessibility * weights["accessibility"] +
            performance * weights["performance"]
        )
        
        return round(overall, 2)
    
    @staticmethod
    def _get_status(score: float) -> str:
        """Get status based on score"""
        if score >= 80:
            return "✅ Excellent"
        elif score >= 60:
            return "✓ Good"
        elif score >= 40:
            return "⚠ Fair"
        else:
            return "❌ Poor"
    
    @staticmethod
    def _get_rating_emoji(score: float) -> str:
        """Get rating emoji"""
        if score >= 80:
            return "🌟"
        elif score >= 60:
            return "👍"
        elif score >= 40:
            return "⚠️"
        else:
            return "❌"
    
    @staticmethod
    def _get_rating_text(score: float) -> str:
        """Get rating text"""
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Fair"
        else:
            return "Needs Improvement"


# Example usage and demonstration
def main():
    """Demonstrate the analyzer with sample data"""
    
    # Initialize analyzer
    analyzer = UIUXAnalyzer()
    
    # Create sample UX metrics
    ux_metrics = UserExperienceMetrics(
        task_completion_rate=85.5,
        time_on_task=120.0,
        error_rate=8.2,
        satisfaction_score=4.2,
        nps_score=45,
        time_to_learn=15.0,
        learnability_score=78.0
    )
    
    # Create accessibility analysis
    accessibility = AccessibilityAnalysis(
        wcag_level=AccessibilityLevel.AA,
        keyboard_navigable=True,
        screen_reader_compatible=True,
        focus_indicators=True,
        alt_text_coverage=92.0,
        aria_labels_used=True,
        color_contrast_compliant=True,
        motion_preferences_respected=True,
        language_specified=True
    )
    
    # Create performance metrics
    performance = PerformanceMetrics(
        page_load_time=1200.0,
        first_contentful_paint=980.0,
        largest_contentful_paint=2100.0,
        cumulative_layout_shift=0.08,
        first_input_delay=65.0,
        total_blocking_time=150.0
    )
    
    # Create responsive design analysis
    responsive = ResponsiveDesignAnalysis(
        breakpoints={
            "mobile": 320,
            "tablet": 768,
            "desktop": 1024,
            "large": 1440
        },
        mobile_first=True,
        touch_target_size=56,
        image_optimization=True,
        viewport_configuration=True
    )
    
    # Create typography analysis
    typography = TypographyAnalysis(
        primary_font="Inter",
        font_sizes={
            "h1": 32,
            "h2": 28,
            "body": 16,
            "small": 14
        },
        line_height_ratio=1.6,
        letter_spacing=0.5,
        max_line_length=65,
        readability_score=0.0
    )
    
    # Calculate readability
    typography.readability_score = typography.calculate_readability()
    
    # Perform complete analysis
    analysis = analyzer.analyze_complete_ux_profile(
        ux_metrics=ux_metrics,
        accessibility=accessibility,
        performance=performance,
        responsive=responsive,
        typography=typography
    )
    
    # Print report
    report = analyzer.generate_professional_report(analysis)
    print(report)
    
    # Save detailed analysis as JSON
    with open("ux_analysis_report.json", "w") as f:
        json.dump(analysis, f, indent=2)
    
    print("\n✅ Detailed analysis saved to 'ux_analysis_report.json'")


if __name__ == "__main__":
    main()

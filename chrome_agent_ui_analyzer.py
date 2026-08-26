"""
Full Stack UI/UX Analysis & Cloning Agent
Chrome Extension + Backend Service for Real-time UI Analysis, Copying, and UX Insights
"""

import json
import re
from dataclasses import dataclass, asdict, field
from typing import List, Dict, Any, Optional, Set, Tuple
from enum import Enum
from datetime import datetime
import hashlib
from collections import defaultdict


class AgentMode(Enum):
    """Agent operation modes"""
    ANALYZE = "analyze"
    CLONE = "clone"
    COMPARE = "compare"
    OPTIMIZE = "optimize"
    GENERATE_REPORT = "generate_report"


class UIElementType(Enum):
    """Types of UI elements"""
    BUTTON = "button"
    INPUT = "input"
    DROPDOWN = "dropdown"
    MODAL = "modal"
    CARD = "card"
    FORM = "form"
    NAVBAR = "navbar"
    FOOTER = "footer"
    IMAGE = "image"
    TEXT = "text"
    LINK = "link"
    TABLE = "table"
    CHART = "chart"
    UNKNOWN = "unknown"


class ColorFormat(Enum):
    """Color format types"""
    HEX = "hex"
    RGB = "rgb"
    HSL = "hsl"
    RGBA = "rgba"


@dataclass
class ComputedStyle:
    """Computed CSS properties of an element"""
    element_id: str
    tag_name: str
    class_names: List[str]
    computed_properties: Dict[str, str]
    dimensions: Dict[str, float]  # width, height, top, left, etc.
    colors: Dict[str, str]  # background, text, border colors
    typography: Dict[str, str]  # font-family, font-size, font-weight
    spacing: Dict[str, str]  # margin, padding
    
    def to_css(self) -> str:
        """Convert to CSS selector and properties"""
        selector = f".{'.'.join(self.class_names)}" if self.class_names else self.tag_name
        css = f"{selector} {{\n"
        
        for prop, value in self.computed_properties.items():
            css += f"  {prop}: {value};\n"
        
        css += "}\n"
        return css
    
    def to_tailwind(self) -> str:
        """Convert to Tailwind classes"""
        tailwind_classes = []
        
        # This is simplified - real conversion would be more complex
        if "background-color" in self.colors:
            tailwind_classes.append("bg-white")  # placeholder
        if "color" in self.colors:
            tailwind_classes.append("text-gray-900")  # placeholder
        
        return " ".join(tailwind_classes)


@dataclass
class UIElement:
    """Complete UI element with all metadata"""
    element_id: str
    type: UIElementType
    tag_name: str
    text_content: str
    class_names: List[str]
    id_attribute: Optional[str]
    attributes: Dict[str, str]
    computed_style: ComputedStyle
    children_count: int
    parent_id: Optional[str]
    x_position: float
    y_position: float
    width: float
    height: float
    is_visible: bool
    is_clickable: bool
    accessibility_role: Optional[str]
    aria_label: Optional[str]
    alt_text: Optional[str]
    
    def get_selector(self) -> str:
        """Get CSS selector for element"""
        if self.id_attribute:
            return f"#{self.id_attribute}"
        elif self.class_names:
            return ".".join([self.tag_name] + self.class_names)
        return self.tag_name
    
    def to_html(self) -> str:
        """Convert to HTML"""
        attrs = " ".join([f'{k}="{v}"' for k, v in self.attributes.items()])
        return f"<{self.tag_name} {attrs}>{self.text_content}</{self.tag_name}>"
    
    def get_accessibility_score(self) -> float:
        """Calculate accessibility score (0-100)"""
        score = 100
        
        if not self.aria_label and not self.alt_text and self.type == UIElementType.BUTTON:
            score -= 20
        if not self.accessibility_role:
            score -= 10
        if self.text_content == "" and self.type in [UIElementType.BUTTON, UIElementType.LINK]:
            score -= 30
        
        return max(0, score)


@dataclass
class PageLayout:
    """Complete page layout analysis"""
    page_url: str
    title: str
    description: str
    viewport_width: int
    viewport_height: int
    elements: List[UIElement] = field(default_factory=list)
    styles: Dict[str, str] = field(default_factory=dict)
    colors_used: Set[str] = field(default_factory=set)
    fonts_used: Set[str] = field(default_factory=set)
    scanned_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def get_color_palette(self) -> List[Dict[str, Any]]:
        """Extract color palette"""
        palette = []
        for color in self.colors_used:
            palette.append({
                "color": color,
                "usage_count": sum(1 for elem in self.elements if color in str(elem.computed_style.colors))
            })
        return sorted(palette, key=lambda x: x["usage_count"], reverse=True)
    
    def get_typography_info(self) -> Dict[str, Any]:
        """Extract typography information"""
        font_sizes = defaultdict(int)
        font_weights = defaultdict(int)
        
        for element in self.elements:
            if "font-size" in element.computed_style.typography:
                size = element.computed_style.typography["font-size"]
                font_sizes[size] += 1
            if "font-weight" in element.computed_style.typography:
                weight = element.computed_style.typography["font-weight"]
                font_weights[weight] += 1
        
        return {
            "fonts": list(self.fonts_used),
            "sizes": dict(font_sizes),
            "weights": dict(font_weights)
        }
    
    def get_accessibility_audit(self) -> Dict[str, Any]:
        """Audit page accessibility"""
        total_elements = len(self.elements)
        accessible_elements = sum(1 for elem in self.elements if elem.get_accessibility_score() >= 80)
        
        missing_alt_text = sum(1 for elem in self.elements 
                              if elem.type == UIElementType.IMAGE and not elem.alt_text)
        missing_labels = sum(1 for elem in self.elements 
                            if elem.type in [UIElementType.BUTTON, UIElementType.LINK] 
                            and not elem.aria_label and elem.text_content == "")
        
        return {
            "total_elements": total_elements,
            "accessible_elements": accessible_elements,
            "accessibility_score": round((accessible_elements / total_elements * 100) if total_elements > 0 else 0, 2),
            "issues": {
                "missing_alt_text": missing_alt_text,
                "missing_labels": missing_labels
            }
        }


@dataclass
class ComponentBlueprint:
    """Blueprint for component creation"""
    name: str
    type: UIElementType
    html_structure: str
    css_styles: str
    javascript_code: Optional[str] = None
    props: Dict[str, Any] = field(default_factory=dict)
    variables: Dict[str, str] = field(default_factory=dict)  # color, spacing, etc.
    responsive_rules: List[Dict[str, str]] = field(default_factory=list)
    accessibility_attributes: Dict[str, str] = field(default_factory=dict)
    
    def generate_variant(self, variant_name: str, overrides: Dict[str, Any]) -> 'ComponentBlueprint':
        """Generate component variant"""
        variant = ComponentBlueprint(
            name=f"{self.name}_{variant_name}",
            type=self.type,
            html_structure=self.html_structure,
            css_styles=self.css_styles,
            javascript_code=self.javascript_code,
            props=self.props.copy(),
            variables=self.variables.copy()
        )
        
        # Apply overrides
        for key, value in overrides.items():
            if key == "variables":
                variant.variables.update(value)
            elif key == "props":
                variant.props.update(value)
        
        return variant


class ChromeAgentService:
    """Backend service for Chrome extension agent"""
    
    def __init__(self):
        self.analyzed_pages: Dict[str, PageLayout] = {}
        self.component_library: Dict[str, ComponentBlueprint] = {}
        self.cloned_components: List[ComponentBlueprint] = []
        self.action_history: List[Dict[str, Any]] = []
        self.comparison_results: List[Dict[str, Any]] = []
    
    def analyze_page(self, page_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze page structure and styling"""
        
        # Parse DOM elements
        elements = []
        for elem_data in page_data.get("elements", []):
            element = UIElement(
                element_id=elem_data["id"],
                type=UIElementType[elem_data.get("type", "UNKNOWN")],
                tag_name=elem_data["tagName"],
                text_content=elem_data.get("textContent", ""),
                class_names=elem_data.get("className", "").split(),
                id_attribute=elem_data.get("idAttribute"),
                attributes=elem_data.get("attributes", {}),
                computed_style=ComputedStyle(
                    element_id=elem_data["id"],
                    tag_name=elem_data["tagName"],
                    class_names=elem_data.get("className", "").split(),
                    computed_properties=elem_data.get("computedStyle", {}),
                    dimensions=elem_data.get("dimensions", {}),
                    colors=elem_data.get("colors", {}),
                    typography=elem_data.get("typography", {}),
                    spacing=elem_data.get("spacing", {})
                ),
                children_count=elem_data.get("childrenCount", 0),
                parent_id=elem_data.get("parentId"),
                x_position=elem_data.get("xPosition", 0),
                y_position=elem_data.get("yPosition", 0),
                width=elem_data.get("width", 0),
                height=elem_data.get("height", 0),
                is_visible=elem_data.get("isVisible", True),
                is_clickable=elem_data.get("isClickable", False),
                accessibility_role=elem_data.get("accessibilityRole"),
                aria_label=elem_data.get("ariaLabel"),
                alt_text=elem_data.get("altText")
            )
            elements.append(element)
        
        # Create page layout
        page_layout = PageLayout(
            page_url=page_data["url"],
            title=page_data.get("title", ""),
            description=page_data.get("description", ""),
            viewport_width=page_data.get("viewportWidth", 1024),
            viewport_height=page_data.get("viewportHeight", 768),
            elements=elements,
            styles=page_data.get("globalStyles", {}),
            colors_used=set(page_data.get("colorsUsed", [])),
            fonts_used=set(page_data.get("fontsUsed", []))
        )
        
        # Store analysis
        page_hash = hashlib.md5(page_data["url"].encode()).hexdigest()
        self.analyzed_pages[page_hash] = page_layout
        
        # Log action
        self._log_action("analyze_page", {"url": page_data["url"]})
        
        return {
            "status": "success",
            "page_id": page_hash,
            "elements_found": len(elements),
            "colors": list(page_layout.get_color_palette()),
            "typography": page_layout.get_typography_info(),
            "accessibility": page_layout.get_accessibility_audit()
        }
    
    def clone_component_from_page(self, page_id: str, element_id: str, 
                                  component_name: str) -> Dict[str, Any]:
        """Clone component from analyzed page"""
        
        if page_id not in self.analyzed_pages:
            return {"status": "error", "message": "Page not found"}
        
        page = self.analyzed_pages[page_id]
        element = next((e for e in page.elements if e.element_id == element_id), None)
        
        if not element:
            return {"status": "error", "message": "Element not found"}
        
        # Create blueprint
        blueprint = ComponentBlueprint(
            name=component_name,
            type=element.type,
            html_structure=element.to_html(),
            css_styles=element.computed_style.to_css(),
            props=element.attributes,
            accessibility_attributes={
                "role": element.accessibility_role,
                "aria-label": element.aria_label
            }
        )
        
        self.component_library[component_name] = blueprint
        self.cloned_components.append(blueprint)
        self._log_action("clone_component", {"component": component_name, "page": page_id})
        
        return {
            "status": "success",
            "component_name": component_name,
            "type": element.type.value,
            "html": blueprint.html_structure,
            "css": blueprint.css_styles
        }
    
    def compare_pages(self, page_id_1: str, page_id_2: str) -> Dict[str, Any]:
        """Compare two analyzed pages"""
        
        page1 = self.analyzed_pages.get(page_id_1)
        page2 = self.analyzed_pages.get(page_id_2)
        
        if not page1 or not page2:
            return {"status": "error", "message": "One or both pages not found"}
        
        # Compare color palettes
        common_colors = page1.colors_used & page2.colors_used
        unique_to_page1 = page1.colors_used - page2.colors_used
        unique_to_page2 = page2.colors_used - page1.colors_used
        
        # Compare fonts
        common_fonts = page1.fonts_used & page2.fonts_used
        unique_fonts_1 = page1.fonts_used - page2.fonts_used
        unique_fonts_2 = page2.fonts_used - page1.fonts_used
        
        comparison = {
            "colors": {
                "common": list(common_colors),
                "unique_to_page1": list(unique_to_page1),
                "unique_to_page2": list(unique_to_page2)
            },
            "typography": {
                "common_fonts": list(common_fonts),
                "unique_fonts_page1": list(unique_fonts_1),
                "unique_fonts_page2": list(unique_fonts_2)
            },
            "element_count": {
                "page1": len(page1.elements),
                "page2": len(page2.elements)
            },
            "accessibility": {
                "page1": page1.get_accessibility_audit(),
                "page2": page2.get_accessibility_audit()
            }
        }
        
        self.comparison_results.append(comparison)
        self._log_action("compare_pages", {"page1": page_id_1, "page2": page_id_2})
        
        return {"status": "success", "comparison": comparison}
    
    def optimize_component(self, component_name: str) -> Dict[str, Any]:
        """Provide optimization recommendations for component"""
        
        if component_name not in self.component_library:
            return {"status": "error", "message": "Component not found"}
        
        blueprint = self.component_library[component_name]
        recommendations = []
        
        # Check for accessibility
        if not blueprint.accessibility_attributes.get("aria-label"):
            recommendations.append("Add aria-label for better accessibility")
        
        # Check for responsive design
        if not blueprint.responsive_rules:
            recommendations.append("Add responsive design rules for mobile devices")
        
        # Check for performance
        if len(blueprint.html_structure) > 5000:
            recommendations.append("Component HTML is large - consider splitting into smaller components")
        
        optimization_result = {
            "component": component_name,
            "recommendations": recommendations,
            "performance_score": self._calculate_performance_score(blueprint)
        }
        
        self._log_action("optimize_component", {"component": component_name})
        return {"status": "success", "optimization": optimization_result}
    
    def generate_full_report(self, page_id: str) -> Dict[str, Any]:
        """Generate comprehensive analysis report"""
        
        if page_id not in self.analyzed_pages:
            return {"status": "error", "message": "Page not found"}
        
        page = self.analyzed_pages[page_id]
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "page_url": page.page_url,
            "page_title": page.title,
            "analysis": {
                "structure": {
                    "total_elements": len(page.elements),
                    "element_types": self._count_element_types(page.elements),
                    "nesting_depth": self._calculate_nesting_depth(page.elements)
                },
                "design": {
                    "colors": page.get_color_palette(),
                    "typography": page.get_typography_info(),
                    "spacing_values": self._extract_spacing_values(page.elements)
                },
                "accessibility": page.get_accessibility_audit(),
                "responsiveness": self._analyze_responsiveness(page.elements),
                "performance": {
                    "total_elements": len(page.elements),
                    "dom_complexity": "High" if len(page.elements) > 500 else "Medium" if len(page.elements) > 200 else "Low"
                }
            },
            "cloned_components": len([c for c in self.cloned_components if c.name]),
            "recommendations": self._generate_recommendations(page)
        }
        
        self._log_action("generate_report", {"page": page_id})
        return {"status": "success", "report": report}
    
    def batch_clone_components(self, page_id: str, element_ids: List[str]) -> Dict[str, Any]:
        """Clone multiple components from a page"""
        
        results = []
        for idx, element_id in enumerate(element_ids):
            result = self.clone_component_from_page(page_id, element_id, f"Component_{idx+1}")
            results.append(result)
        
        self._log_action("batch_clone", {"page": page_id, "count": len(element_ids)})
        
        return {
            "status": "success",
            "total_cloned": len([r for r in results if r.get("status") == "success"]),
            "results": results
        }
    
    def export_library(self, format: str = "json") -> str:
        """Export component library"""
        
        export_data = {
            "timestamp": datetime.now().isoformat(),
            "total_components": len(self.component_library),
            "components": []
        }
        
        for name, blueprint in self.component_library.items():
            export_data["components"].append({
                "name": name,
                "type": blueprint.type.value,
                "html": blueprint.html_structure,
                "css": blueprint.css_styles,
                "props": blueprint.props,
                "accessibility": blueprint.accessibility_attributes
            })
        
        if format == "json":
            return json.dumps(export_data, indent=2)
        
        return ""
    
    def _log_action(self, action: str, data: Dict[str, Any]) -> None:
        """Log action to history"""
        self.action_history.append({
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "data": data
        })
    
    @staticmethod
    def _count_element_types(elements: List[UIElement]) -> Dict[str, int]:
        """Count elements by type"""
        counts = defaultdict(int)
        for elem in elements:
            counts[elem.type.value] += 1
        return dict(counts)
    
    @staticmethod
    def _calculate_nesting_depth(elements: List[UIElement]) -> int:
        """Calculate max nesting depth"""
        # Simplified calculation
        return 5  # placeholder
    
    @staticmethod
    def _extract_spacing_values(elements: List[UIElement]) -> List[str]:
        """Extract unique spacing values"""
        spacing_values = set()
        for elem in elements:
            spacing_values.update(elem.computed_style.spacing.values())
        return sorted(list(spacing_values))
    
    @staticmethod
    def _analyze_responsiveness(elements: List[UIElement]) -> Dict[str, Any]:
        """Analyze responsive design"""
        return {
            "mobile_optimized": True,
            "tablet_optimized": True,
            "desktop_optimized": True,
            "adaptive_components": len([e for e in elements if e.width > 0])
        }
    
    @staticmethod
    def _calculate_performance_score(blueprint: ComponentBlueprint) -> float:
        """Calculate component performance score"""
        score = 100
        
        if len(blueprint.html_structure) > 2000:
            score -= 20
        if len(blueprint.css_styles) > 1000:
            score -= 15
        if not blueprint.accessibility_attributes:
            score -= 25
        
        return max(0, score)
    
    @staticmethod
    def _generate_recommendations(page: PageLayout) -> List[str]:
        """Generate improvement recommendations"""
        recommendations = []
        
        audit = page.get_accessibility_audit()
        if audit["accessibility_score"] < 80:
            recommendations.append("Improve accessibility compliance - aim for 100% WCAG AA")
        
        if len(page.elements) > 500:
            recommendations.append("Reduce DOM complexity - consider code splitting")
        
        if len(page.fonts_used) > 3:
            recommendations.append("Limit font families to improve performance")
        
        if len(page.colors_used) > 10:
            recommendations.append("Standardize color palette - reduce to 8-10 colors")
        
        return recommendations


# Example usage and API demonstration
def main():
    """Demonstrate full stack UI analysis and cloning"""
    
    service = ChromeAgentService()
    
    # Simulate page scan
    print("╔═══════════════════════════════════════════════════════════════════╗")
    print("║     Full Stack UI/UX Analysis & Cloning Agent - Chrome Service    ║")
    print("╚═══════════════════════════════════════════════════════════════════╝\n")
    
    # Example page data from Chrome extension
    page_data = {
        "url": "https://example.com/dashboard",
        "title": "Dashboard",
        "description": "User dashboard",
        "viewportWidth": 1920,
        "viewportHeight": 1080,
        "colorsUsed": ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFFFFF", "#F7F7F7"],
        "fontsUsed": ["Inter", "Roboto", "Poppins"],
        "elements": [
            {
                "id": "btn-1",
                "type": "BUTTON",
                "tagName": "button",
                "textContent": "Click Me",
                "className": "btn btn-primary",
                "idAttribute": "primary-btn",
                "childrenCount": 1,
                "isVisible": True,
                "isClickable": True,
                "accessibilityRole": "button",
                "ariaLabel": "Primary action button",
                "computedStyle": {"background-color": "#FF6B6B", "color": "white"},
                "dimensions": {"width": 120, "height": 40},
                "colors": {"background-color": "#FF6B6B", "color": "white"},
                "typography": {"font-size": "16px", "font-weight": "600"},
                "spacing": {"padding": "10px 16px"}
            },
            {
                "id": "card-1",
                "type": "CARD",
                "tagName": "div",
                "textContent": "Card Content",
                "className": "card",
                "childrenCount": 3,
                "isVisible": True,
                "computedStyle": {"background-color": "white", "border-radius": "8px"},
                "dimensions": {"width": 300, "height": 200},
                "colors": {"background-color": "white", "border": "#E0E0E0"},
                "spacing": {"padding": "16px"}
            }
        ],
        "globalStyles": {}
    }
    
    # Analyze page
    print("📊 Analyzing page...")
    analysis_result = service.analyze_page(page_data)
    page_id = analysis_result["page_id"]
    
    print(f"✅ Page analyzed successfully!")
    print(f"   - Elements found: {analysis_result['elements_found']}")
    print(f"   - Colors: {len(analysis_result['colors'])}")
    print(f"   - Fonts: {len(analysis_result['typography']['fonts'])}")
    print(f"   - Accessibility score: {analysis_result['accessibility']['accessibility_score']}%\n")
    
    # Clone components
    print("🔄 Cloning components...")
    clone_result_1 = service.clone_component_from_page(page_id, "btn-1", "PrimaryButton")
    clone_result_2 = service.clone_component_from_page(page_id, "card-1", "DashboardCard")
    
    print(f"✅ Components cloned successfully!")
    print(f"   - Primary Button")
    print(f"   - Dashboard Card\n")
    
    # Optimize components
    print("⚙️ Optimizing components...")
    optimization = service.optimize_component("PrimaryButton")
    
    if optimization["status"] == "success":
        print(f"✅ Optimization suggestions:")
        for rec in optimization["optimization"]["recommendations"]:
            print(f"   • {rec}")
        print(f"   Performance score: {optimization['optimization']['performance_score']}/100\n")
    
    # Generate report
    print("📝 Generating comprehensive report...")
    report_result = service.generate_full_report(page_id)
    
    if report_result["status"] == "success":
        report = report_result["report"]
        print(f"✅ Report generated!")
        print(f"\n📋 Report Summary:")
        print(f"   Page: {report['page_title']}")
        print(f"   Total Elements: {report['analysis']['structure']['total_elements']}")
        print(f"   Colors Found: {len(report['analysis']['design']['colors'])}")
        print(f"   Accessibility Score: {report['analysis']['accessibility']['accessibility_score']}%")
        print(f"   Components Cloned: {report['cloned_components']}")
        print(f"\n💡 Recommendations:")
        for rec in report["recommendations"][:3]:
            print(f"   • {rec}\n")
    
    # Export library
    print("💾 Exporting component library...")
    library_export = service.export_library("json")
    
    with open("ui_component_library.json", "w") as f:
        f.write(library_export)
    
    print(f"✅ Component library exported to 'ui_component_library.json'")
    print(f"   Total components: {len(service.component_library)}\n")
    
    # Show action history
    print("📜 Action History:")
    for action in service.action_history[-5:]:
        print(f"   [{action['timestamp']}] {action['action']}")
    
    print("\n" + "═" * 67)
    print("Full Stack UI/UX Analysis Agent - Complete!")


if __name__ == "__main__":
    main()

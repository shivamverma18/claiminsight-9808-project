import re
import random
from datetime import datetime

class DescriptionGenerator:
    def __init__(self):
        print("✅ Enhanced Description Generator initialized!")
        
        # Define damage component keywords
        self.component_keywords = {
            'glass': ['windshield', 'window', 'glass', 'pane', 'mirror'],
            'body': ['roof', 'hood', 'door', 'fender', 'bumper', 'panel', 'quarter panel'],
            'paint': ['paint', 'finish', 'clear coat', 'primer', 'color'],
            'structural': ['frame', 'chassis', 'support', 'beam', 'pillar'],
            'electrical': ['headlight', 'taillight', 'signal', 'wiring', 'battery'],
            'interior': ['seat', 'dashboard', 'carpet', 'upholstery', 'console']
        }
        
        # Cost ranges in INR
        self.cost_ranges = {
            'minor': '3,000 - 10,000',
            'moderate': '10,000 - 40,000',
            'severe': '40,000 - 2,00,000'
        }
        
        # Repair levels
        self.repair_levels = {
            'minor': 'Low (simple repair)',
            'moderate': 'Medium (multiple parts)',
            'severe': 'High (structural or critical)'
        }

    def calculate_severity_score(self, caption, damage_type):
        """Calculate AI-based severity score 0-100 based on keywords and damage type."""
        # Defensive coercion
        caption_text = "" if caption is None else str(caption)
        caption_lower = caption_text.lower()
        damage_type_lower = str(damage_type).lower() if damage_type else ""
        
        # Start with base score based on damage type
        base_scores = {
            'fire': 60, 'burn': 60, 'smoke': 55, 'blaze': 70,
            'flood': 60, 'water': 55, 'rain': 50, 'leak': 45,
            'hail': 50, 'ice': 45, 'stone': 40,
            'collision': 70, 'crash': 75, 'accident': 70, 'impact': 65,
            'vandalism': 45, 'scratch': 25, 'broken': 50,
            'storm': 55, 'wind': 50, 'tree': 60, 'branch': 45,
            'theft': 40, 'burglary': 35
        }
        
        # Find matching damage type for base score
        score = 50  # Default base for moderate
        for damage_key, damage_score in base_scores.items():
            if damage_key in damage_type_lower:
                score = damage_score
                break
        
        # Severity indicators from caption
        severity_indicators = {
            'severe': [('severe', 25), ('major', 20), ('extensive', 25), ('destroyed', 30), 
                      ('broken', 15), ('smashed', 20), ('wrecked', 25), ('totaled', 30),
                      ('crushed', 25), ('shattered', 20), ('demolished', 30), ('structural', 20),
                      ('critical', 25), ('dangerous', 20), ('unsafe', 20)],
            'moderate': [('moderate', 15), ('multiple', 10), ('several', 8), ('significant', 12),
                        ('damaged', 10), ('dents', 8), ('cracks', 10), ('bent', 12),
                        ('twisted', 15), ('scratched', 5), ('noticeable', 8), ('obvious', 8)],
            'minor': [('minor', -10), ('small', -10), ('slight', -15), ('light', -20),
                     ('few', -10), ('scratch', -15), ('scratches', -15), ('ding', -10),
                     ('chip', -10), ('mark', -20), ('cosmetic', -25), ('superficial', -30)]
        }
        
        # Apply severity adjustments from caption
        applied_indicators = []
        for level, indicators in severity_indicators.items():
            for keyword, points in indicators:
                if keyword in caption_lower:
                    score += points
                    applied_indicators.append((keyword, points))
                    # Break after first match from each level to avoid over-scoring
                    break
        
        # Add score for damage extent indicators
        extent_indicators = [
            ('completely', 25), ('fully', 20), ('entirely', 18),
            ('partially', 10), ('mostly', 15), ('largely', 12),
            ('slightly', -15), ('lightly', -20), ('barely', -25)
        ]
        
        for indicator, points in extent_indicators:
            if indicator in caption_lower:
                score += points
                break
        
        # Add score for urgency indicators
        urgency_indicators = [
            ('urgent', 20), ('immediate', 25), ('emergency', 30),
            ('prompt', 15), ('quick', 10), ('asap', 20)
        ]
        
        for indicator, points in urgency_indicators:
            if indicator in caption_lower:
                score += points
                break
        
        # Ensure score is within bounds
        score = min(100, max(0, score))
        
        # Debug logging
        print(f"DEBUG: Severity calculation - Damage type: {damage_type}, Final score: {score}")
        print(f"DEBUG: Applied indicators: {applied_indicators}")
        
        return score

    def determine_severity_level(self, score):
        """Convert score to severity level with adjusted thresholds"""
        if score >= 61:
            return 'severe'
        elif score >= 31:
            return 'moderate'
        else:
            return 'minor'

    def detect_affected_components(self, caption, damage_type):
        """Detect affected components from caption and damage type"""
        caption_text = "" if caption is None else str(caption)
        caption_lower = caption_text.lower()
        damage_type_lower = str(damage_type).lower() if damage_type else ""
        detected_components = []
        
        # Damage-type specific components
        damage_components = {
            'fire': ['Charred surfaces', 'Soot damage', 'Heat-affected areas', 'Burn marks'],
            'flood': ['Water damage', 'Moisture intrusion', 'Mold risk areas', 'Corroded parts'],
            'water': ['Water damage', 'Moisture intrusion', 'Mold risk areas', 'Corroded parts'],
            'hail': ['Dented body panels', 'Broken glass', 'Pitted surfaces', 'Cracked trim'],
            'storm': ['Wind damage', 'Debris impact', 'Water intrusion', 'Structural stress'],
            'collision': ['Body damage', 'Structural misalignment', 'Paint scratches', 'Broken parts'],
            'vandalism': ['Paint scratches', 'Broken glass', 'Dented panels', 'Graffiti damage']
        }
        
        # Add damage-type specific components
        for damage_key, components in damage_components.items():
            if damage_key in damage_type_lower:
                for component in components:
                    if component not in detected_components:
                        detected_components.append(component)
        
        # Detect from caption keywords
        for component_type, keywords in self.component_keywords.items():
            for keyword in keywords:
                if keyword in caption_lower:
                    # Format component names
                    if component_type == 'glass':
                        comp_name = 'Broken windshield' if 'windshield' in caption_lower else 'Window glass damage'
                    elif component_type == 'body':
                        if 'roof' in caption_lower:
                            comp_name = 'Roof dents'
                        elif 'door' in caption_lower:
                            comp_name = 'Door damage'
                        else:
                            comp_name = 'Body panel damage'
                    elif component_type == 'paint':
                        comp_name = 'Paint damage'
                    elif component_type == 'structural':
                        comp_name = 'Structural damage'
                    elif component_type == 'electrical':
                        comp_name = 'Electrical component damage'
                    elif component_type == 'interior':
                        comp_name = 'Interior damage'
                    else:
                        comp_name = f'{component_type.capitalize()} damage'
                    
                    if comp_name not in detected_components:
                        detected_components.append(comp_name)
        
        # Default components if none detected
        if not detected_components:
            if 'fire' in damage_type_lower:
                detected_components = ['Charred surfaces', 'Soot damage', 'Heat-affected areas']
            elif 'flood' in damage_type_lower or 'water' in damage_type_lower:
                detected_components = ['Water damage', 'Moisture intrusion', 'Mold risk']
            elif 'hail' in damage_type_lower:
                detected_components = ['Dented panels', 'Body damage', 'Paint damage']
            else:
                detected_components = ['Body damage', 'Paint scratches']
        
        return detected_components

    def enhance_description_with_features(self, image_caption, damage_type, user_data=None):
        """Generate enhanced description with all new features - FIXED VERSION"""
        # Defensive: ensure caption is string to avoid attribute errors
        image_caption_text = "" if image_caption is None else str(image_caption)
        try:
            # Calculate severity score and level
            severity_score = self.calculate_severity_score(image_caption_text, damage_type)
            severity_level = self.determine_severity_level(severity_score)
            
            # Detect affected components
            affected_components = self.detect_affected_components(image_caption_text, damage_type)
            
            # Get cost range and repair level - USE CONSISTENT VALUES
            cost_range = self.cost_ranges.get(severity_level, '₹10,000 – ₹40,000')
            repair_level = self.repair_levels.get(severity_level, 'Medium (multiple parts)')
            
            print(f"DEBUG: Generator returning - Score: {severity_score}, Level: {severity_level}")
            print(f"DEBUG: Components: {affected_components}")
            print(f"DEBUG: Repair: {repair_level}, Cost: {cost_range}")
            
            # Create professional description with THE SAME VALUES
            description = self.create_enhanced_description(
                image_caption_text, 
                damage_type, 
                severity_level,
                severity_score,
                affected_components,  # Pass the actual list
                repair_level,
                cost_range,
                user_data
            )
            
            return {
                'description': description,
                'severity_score': severity_score,  # Same as above
                'severity_level': severity_level,  # Same as above
                'affected_components': ', '.join(affected_components),  # Consistent format
                'repair_level': repair_level,  # Same as above
                'cost_range': cost_range  # Same as above
            }
            
        except Exception as e:
            # Log error and return a reasonable fallback
            print(f"[Error in enhance_description_with_features]: {e}")
            import traceback
            traceback.print_exc()
            
            # Determine fallback based on damage type
            damage_type_lower = str(damage_type).lower() if damage_type else ""
            if 'fire' in damage_type_lower:
                fallback_score = 65
            elif 'flood' in damage_type_lower or 'water' in damage_type_lower:
                fallback_score = 60
            elif 'hail' in damage_type_lower:
                fallback_score = 50
            elif 'collision' in damage_type_lower or 'crash' in damage_type_lower:
                fallback_score = 70
            else:
                fallback_score = 50
            
            fallback_level = self.determine_severity_level(fallback_score)
            fallback_components = self.detect_affected_components("", damage_type)
            fallback_cost = self.cost_ranges.get(fallback_level, '₹10,000 - ₹40,000')
            fallback_repair = self.repair_levels.get(fallback_level, 'Medium (multiple parts)')
            fallback_description = f"Professional assessment confirms {damage_type}. AI analysis indicates {fallback_level} damage level."
            
            print(f"DEBUG: Fallback - Score: {fallback_score}, Level: {fallback_level}")
            
            return {
                'description': fallback_description,
                'severity_score': fallback_score,
                'severity_level': fallback_level,
                'affected_components': ', '.join(fallback_components),
                'repair_level': fallback_repair,
                'cost_range': fallback_cost
            }

    def create_enhanced_description(self, caption, damage_type, severity_level, severity_score, 
                                   affected_components, repair_level, cost_range, user_data):
        """Create comprehensive professional description - REMOVED DUPLICATE SUMMARY"""
        
        # Ensure affected_components is a list
        if isinstance(affected_components, str):
            components_list = [comp.strip() for comp in affected_components.split(',')]
        else:
            components_list = affected_components
        
        # Convert to string for display
        components_str = ', '.join(components_list) if isinstance(components_list, list) else str(components_list)
        
        # Debug
        print(f"DEBUG in create_enhanced_description:")
        print(f"  Score: {severity_score}, Level: {severity_level}")
        print(f"  Components: {components_list}")
        print(f"  Repair: {repair_level}, Cost: {cost_range}")
        
        # Header with client info if available
        header = ""
        if user_data and user_data.get('policy_holder_name'):
            header = f"CLAIM ASSESSMENT REPORT\n"
            header += f"Policy Holder: {user_data.get('policy_holder_name', 'N/A')}\n"
            if user_data.get('contact_email') or user_data.get('contact_phone'):
                header += f"Contact: {user_data.get('contact_email', '')} {user_data.get('contact_phone', '')}\n"
            if user_data.get('property_address'):
                header += f"Location: {user_data.get('property_address', '')}, "
                header += f"{user_data.get('city', '')}, {user_data.get('state', '')} {user_data.get('zip_code', '')}\n"
            header += "="*50 + "\n\n"
        
        # REMOVED: The duplicate DAMAGE ASSESSMENT SUMMARY section
        # We'll start directly with DETAILED ANALYSIS
        
        # Detailed Analysis - START HERE (no duplicate summary)
        analysis = "DETAILED ANALYSIS:\n"
        analysis += f"Image Analysis: {caption}\n\n"
        
        # Use the EXACT same severity level and score
        severity_descriptions = {
            'severe': f"**CRITICAL DAMAGE DETECTED** (Score: {severity_score}/100)\n"
                      f"The damage assessment indicates extensive structural compromise requiring immediate attention. "
                      f"Multiple critical components are affected, posing safety risks if not addressed promptly.\n",
            'moderate': f"**SIGNIFICANT DAMAGE IDENTIFIED** (Score: {severity_score}/100)\n"
                       f"The assessment reveals considerable damage affecting operational integrity. "
                       f"Professional repairs are necessary to restore full functionality and prevent further deterioration.\n",
            'minor': f"**MINOR DAMAGE OBSERVED** (Score: {severity_score}/100)\n"
                    f"The assessment indicates superficial damage with limited impact on functionality. "
                    f"Repairs can be completed through routine maintenance procedures.\n"
        }
        
        analysis += severity_descriptions.get(severity_level, "")
        analysis += "\n"
        
        # Component Breakdown
        analysis += "COMPONENT BREAKDOWN:\n"
        for i, component in enumerate(components_list, 1):
            analysis += f"{i}. {component}\n"
        analysis += "\n"
        
        # Recommendations
        recommendations = "RECOMMENDATIONS:\n"
        
        if severity_level == 'severe':
            recommendations += "IMMEDIATE ACTION REQUIRED: Contact certified structural or auto-repair professionals within 24 hours to prevent further deterioration and ensure critical issues are addressed promptly.\n"
            recommendations += "SAFETY FIRST: Do not enter, touch, or operate the affected area until a qualified technician performs a safety inspection to avoid injury or secondary damage.\n"
            recommendations += "THOROUGH DOCUMENTATION: Capture high-quality photos and videos of all damaged surfaces from multiple angles, including close-ups, wide shots, and any visible structural impact.\n"
            recommendations += "PROFESSIONAL ASSESSMENT: Arrange a full structural and functional evaluation to identify hidden issues such as internal cracks, compromised supports, or electrical hazards.\n\n"
        elif severity_level == 'moderate':
            recommendations += "PRIORITY REPAIRS: Book repair services within 7-10 days to prevent the moderate damage from escalating into severe structural or functional problems.\n"
            recommendations += "PREVENTIVE MEASURES: Cover exposed surfaces, seal vulnerable areas, or temporarily isolate the damaged section.\n"
            recommendations += "MULTIPLE QUOTES: Request 2-3 professional estimates from certified repair shops to compare pricing, part quality, timelines, and warranty options.\n"
            recommendations += "QUALITY PARTS: Ensure the repair center uses OEM or equivalent high-grade replacement parts to maintain durability, performance, and original manufacturer standards.\n\n"
        else:
            recommendations += "SCHEDULED MAINTENANCE: Plan repairs at your convenience—minor issues are not urgent but should still be addressed to maintain long-term safety and appearance.\n"
            recommendations += "COSMETIC REPAIR: Focus on restoring paint, surface finish, and small dents or scratches to prevent rust formation and keep the property in good condition.\n"
            recommendations += "PREVENTIVE CARE: After repairs, apply protective coatings, sealants, or wax layers to strengthen surfaces against future exposure or minor impacts.\n"
            recommendations += "REGULAR INSPECTION: Periodically check the repaired areas for signs of expansion, discoloration, or structural change to ensure the issue remains stable.\n"
        
        recommendations += "\n"
        
        # Cost Estimate
        cost_estimate = f"COST ESTIMATE GUIDANCE:\n"
        cost_estimate += f"Based on damage severity and affected components, the estimated repair cost falls within:\n"
        cost_estimate += f"**{cost_range}**\n\n"
        cost_estimate += "Note: This is a preliminary estimate. Actual costs may vary based on:\n"
        cost_estimate += "- Labor rates in your area\n- Parts availability\n- Additional hidden damage\n- Insurance coverage terms\n"
        
        # Footer
        footer = "\n" + "="*0 + "\n"
        # footer += "This report was generated by ClaimInsight AI Assessment System\n"
        # footer += f"Report Date: {self._get_current_date()}\n"
        # footer += "Confidential - For Insurance Claim Purposes Only\n"
        
        # Combine all sections - NO DUPLICATE SUMMARY
        full_description = header + analysis + recommendations + cost_estimate + footer
        
        return full_description

    def _get_current_date(self):
        """Get current date in readable format"""
        return datetime.now().strftime("%B %d, %Y at %I:%M %p")

    def _ensure_period(self, text: str) -> str:
        """Ensure text ends with a period"""
        text = text.strip()
        if not text:
            return text
        if text[-1] not in ".!?":
            return text + "."
        return text

    def format_into_bullets(self, long_text):
        """Format text into bullet points"""
        sentences = [s.strip() for s in long_text.split(".") if s.strip()]
        bullet_lines = [f"• {s}." for s in sentences]
        return "\n".join(bullet_lines)
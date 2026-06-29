from datetime import date
from typing import Optional
from pydantic import BaseModel

# กำหนดโครงสร้างข้อมูลด้วย Pydantic (เหมาะสำหรับทำ API ด้วย FastAPI)
class FitnessTestRecord(BaseModel):
    athlete_name: str
    height_cm: float
    weight_kg: float
    resting_hr: int
    hr_recovery_1min: Optional[int] = None

class SportsScienceEngine:
    @staticmethod
    def calculate_bmi(weight_kg: float, height_cm: float) -> float:
        """คำนวณดัชนีมวลกาย (BMI)"""
        height_m = height_cm / 100
        return round(weight_kg / (height_m ** 2), 2)

    @staticmethod
    def estimate_vo2max(hr_recovery: int) -> float:
        """
        จำลองสมการทำนาย VO2max จาก Heart Rate Recovery (HRR)
        *หมายเหตุ: เป็นสมการจำลอง คุณสามารถปรับแก้สมการตามเปเปอร์อ้างอิงของจริงได้
        """
        # ตัวอย่างสมการจำลอง: ยิ่งหัวใจฟื้นตัวลงมาต่ำ (HRR ต่ำ) ยิ่งฟิต
        vo2max = 85.0 - (hr_recovery * 0.35) 
        return round(vo2max, 2)

    @staticmethod
    def check_overtraining_alert(resting_hr: int, baseline_hr: int = 60) -> str:
        """
        Safe Coaching: ตรวจสอบภาวะ Overtraining จาก Resting HR ที่สูงผิดปกติ
        """
        if resting_hr > baseline_hr + 10:
            return "⚠️ ALERT: Resting HR สูงกว่าปกติ 10 BPM อาจมีภาวะ Overtraining (เหนื่อยล้าสะสม) ควรลดความเข้มข้นของการฝึกซ้อมลง"
        return "✅ STATUS: ปกติ (พร้อมสำหรับการฝึกซ้อม)"

# --- ตัวอย่างการใช้งาน (Test Run) ---
if __name__ == "__main__":
    # รับข้อมูลจากการทดสอบของนักกีฬา
    test_data = FitnessTestRecord(
        athlete_name="วิว กุลวุฒิ",
        height_cm=175.0,
        weight_kg=68.0,
        resting_hr=72,  # สมมติว่าพักผ่อนน้อย HR เลยดีดขึ้น
        hr_recovery_1min=110
    )

    engine = SportsScienceEngine()
    
    # 1. คำนวณ BMI
    bmi = engine.calculate_bmi(test_data.weight_kg, test_data.height_cm)
    
    # 2. คำนวณ VO2max อัตโนมัติ
    vo2max = engine.estimate_vo2max(test_data.hr_recovery_1min)
    
    # 3. ตรวจสอบความปลอดภัย
    safety_status = engine.check_overtraining_alert(test_data.resting_hr, baseline_hr=58)

    print(f"--- ผลการประมวลผล: {test_data.athlete_name} ---")
    print(f"BMI: {bmi}")
    print(f"Estimated VO2Max: {vo2max} ml/kg/min")
    print(f"Safe Coaching Monitor: {safety_status}")

-- สร้างตารางข้อมูลพื้นฐานนักกีฬา (Athlete Profile)
CREATE TABLE athletes (
    athlete_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    date_of_birth DATE NOT NULL,
    gender VARCHAR(10),
    dominant_hand VARCHAR(10) CHECK (dominant_hand IN ('Left', 'Right', 'Both')),
    injury_history TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- สร้างตารางเก็บบันทึกผลการทดสอบสมรรถภาพ (Fitness Test Records)
CREATE TABLE fitness_tests (
    test_id SERIAL PRIMARY KEY,
    athlete_id INT REFERENCES athletes(athlete_id) ON DELETE CASCADE,
    test_date DATE NOT NULL,
    
    -- กายภาพพื้นฐาน
    height_cm DECIMAL(5,2) NOT NULL,
    weight_kg DECIMAL(5,2) NOT NULL,
    bmi DECIMAL(5,2),
    resting_hr INT NOT NULL,
    
    -- ดัชนีสมรรถภาพเฉพาะกีฬาแบดมินตัน
    agility_t_test_sec DECIMAL(5,2),       -- ความคล่องตัว (T-Test)
    agility_hexagon_sec DECIMAL(5,2),      -- ความคล่องตัว (Hexagon Test)
    vertical_jump_cm DECIMAL(5,2),         -- กำลังระเบิด (กระโดดสูง)
    sit_and_reach_cm DECIMAL(5,2),         -- ความยืดหยุ่น (นั่งก้มตัว)
    core_plank_sec INT,                    -- ความแข็งแรงแกนกลางลำตัว (วินาที)
    rsa_average_sec DECIMAL(5,2),          -- ความทนทานของสปีด (Anaerobic)
    
    -- ระบบไหลเวียนเลือด (อ้างอิงเอกสารการวัดการฟื้นตัวของหัวใจ)
    hr_recovery_1min INT,                  -- อัตราเต้นหัวใจฟื้นตัวนาทีที่ 1
    vo2max_estimated DECIMAL(5,2),         -- ค่า VO2max ที่ระบบประเมินให้
    
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

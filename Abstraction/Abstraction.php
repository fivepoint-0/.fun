<?php
    class ROne {
        public $a;
        public $b;
        public $c;
        public $d;
        public $e;
        public $f;
        public function __construct($a, $b, $c, $d, $e, $f) {
            $this->a = $a;
            $this->b = $b;
            $this->c = $c;
            $this->d = $d;
            $this->e = $e;
            $this->f = $f;
        }
        public function __toString() {
            return json_encode(array(
                "A"=>$this->a,
                "B"=>$this->b,
                "C"=>$this->c,
                "D"=>$this->d,
                "E"=>$this->e,
                "F"=>$this->f,
            ));
        }
    }
    class RTwo extends ROne {
        public function __construct($a, $b, $c, $d, $e) {
            parent::__construct($a, $b, $c, $d, $e, 1);
        }
    }
    class RThree extends RTwo {
        public function __construct($a, $b, $c, $d) {
            parent::__construct($a, $b, $c, $d, 1);
        }
    }
    $r1 = new ROne(1, 2, 3, 4, 5, 6);
    $r2 = new RTwo(1, 2, 3, 4, 5);
    $r3 = new RThree(1, 2, 3, 4);
    print($r3);

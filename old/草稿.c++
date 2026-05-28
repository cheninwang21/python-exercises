class A{

};
class B: public A{
    ......
    public:
        B& operator = (const B& b){
            if(&b == this) return *this;
            *(A*)this = b;
            ......
            return *this;
        }
};
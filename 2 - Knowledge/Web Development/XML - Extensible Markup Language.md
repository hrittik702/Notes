> Topics : XML: Document type, definition (DTD), XML schemes, Object Models, presenting and using XML, Using XML Processors: DOM and SAX

1. **Introduction to XML** - What XML is, why it exists, syntax, structure and rules.
2. **DTD (Document Type Definition)** -  Defining the legal structure and elements of XML.
3. **XML Schema (XSD)**  -  Defining XML structure, data types and validation rules.
4. **XML Object Models** - Understanding how XML documents are represented and accessed.
5. **Presenting and Using XML** - Displaying XML data and using it in applications.
6. **XML Processors: DOM and SAX* -  How applications read and process XML documents.

## **1. Introduction to XML**

### **What is XML?**

**XML (Extensible Markup Language)** is a markup language used to ==store, structure, and exchange data== between different applications.

It was designed by W3C (World Wide Web Consortium).

The important thing to understand is:

- HTML focuses on displaying data.
- XML focuses on storing and describing data.

### **HTML vs XML**

|HTML|XML|
|---|---|
|Displays data|Stores and transports data|
|Uses predefined tags|Allows custom tags|
|Focuses on presentation|Focuses on data structure|
|Some errors may be tolerated|Must follow strict syntax rules|

### **Example**

Suppose we want to store student information.

**XML document:**

```
<?xml version="1.0" encoding="UTF-8"?>

<student>
    <name>Rahul</name>
    <roll>101</roll>
    <branch>CSE</branch>
    <semester>5</semester>
</student>
```

Here:

- `<student>` is the root element.
- `<name>`, `<roll>`, `<branch>` are child elements.
- `Rahul`, `101`, etc. are element values.

Notice that we created our own tags. That's the meaning of _Extensible_.

### **Basic rules of XML**

An XML document must follow these rules:

1. **Single root element:** Every XML document must have exactly one root element.
2. **Proper closing tags:** Every opened tag must be closed.
3. **Case-sensitive:** `<Name>` and `<name>` are different.
4. **Proper nesting:** Elements must be nested correctly.
5. **Quoted attributes:** Attribute values must be enclosed in quotes.

Example of valid nesting:

```
<student>
    <name>Rahul</name>
</student>
```

Invalid nesting:

```
<student>
    <name>Rahul</student>
</name>
```

### **Well-formed vs Valid XML**

These two terms are important for exams.

- **Well-formed XML:** Follows all XML syntax rules.
- **Valid XML:** Is well-formed and also follows a defined structure, such as DTD or XML Schema.

Exam tip

A valid XML document is always well-formed, but a well-formed XML document is not necessarily valid.

## **2. Document Type Definition (DTD)**

### **What is DTD?**

**DTD (Document Type Definition)** defines the legal structure of an XML document.

It specifies:

- Which elements are allowed.
- Which elements can be nested inside other elements.
- The order of elements.
- Which attributes are allowed.
- Whether elements are optional or mandatory.

Think of DTD as a blueprint for an XML document.

### **Example without DTD**

```
<student>
    <name>Rahul</name>
    <roll>101</roll>
    <branch>CSE</branch>
</student>
```

Now imagine we want every student to have exactly these three elements in this order.

We can define that using DTD.

### **Creating a DTD**

**Step 1: Create a DTD file (**`student.dtd`**)**

```
<!ELEMENT student (name, roll, branch)>
<!ELEMENT name (#PCDATA)>
<!ELEMENT roll (#PCDATA)>
<!ELEMENT branch (#PCDATA)>
```

Explanation:

|Declaration|Meaning|
|---|---|
|`<!ELEMENT>`|Declares an XML element|
|`student`|Parent element|
|`(name, roll, branch)`|Required child elements in order|
|`#PCDATA`|Parsed Character Data (text content)|

**Step 2: Connect DTD with XML**

```
<?xml version="1.0"?>

<!DOCTYPE student SYSTEM "student.dtd">

<student>
    <name>Rahul</name>
    <roll>101</roll>
    <branch>CSE</branch>
</student>
```

Now the XML document can be validated against the DTD.

### **Types of DTD**

There are two types:

**1. Internal DTD**

DTD is written inside the XML document itself.

```
<!DOCTYPE student [
    <!ELEMENT student (name, roll)>
    <!ELEMENT name (#PCDATA)>
    <!ELEMENT roll (#PCDATA)>
]>
```

**2. External DTD**

DTD is stored in a separate `.dtd` file and linked using `SYSTEM`.

```
<!DOCTYPE student SYSTEM "student.dtd">
```

### **Important DTD symbols**

| Symbol | Meaning |  
|---|---|  
| `,` | Elements must appear in sequence |  
| `|` | Either one element or another |  
| `?` | Zero or one occurrence |  
| `*` | Zero or more occurrences |  
| `+` | One or more occurrences |

Example:

```
<!ELEMENT student (name, phone*)>
```

This means a student must have a name and can have zero or more phone elements.

### **Advantages of DTD**

1. Defines the structure of XML documents.
    
2. Helps validate XML data.
    
3. Maintains consistency between documents.
    
4. Supports reusable document structures.
    

### **Limitations of DTD**

1. Does not support rich data types like integer, date, and Boolean.
    
2. Uses its own syntax rather than XML syntax.
    
3. Provides limited control over data validation.
    
4. Does not support XML namespaces as effectively as XML Schema.
    

## **3. XML Schema (XSD)**

### **What is XML Schema?**

**XML Schema Definition (XSD)** is used to define the structure, elements, attributes, and data types of an XML document.

It is more powerful than DTD because it supports different data types and advanced validation rules.

Think of it this way:

- DTD checks whether the document has the correct structure.
    
- XSD checks structure as well as the type and restrictions of data.
    

### **Example**

Suppose our student XML contains:

```
<student>
    <name>Rahul</name>
    <roll>101</roll>
    <age>21</age>
</student>
```

We want:

- `name` to contain text.
    
- `roll` to contain an integer.
    
- `age` to contain an integer.
    

**Step 1: Create** `student.xsd`

```
<?xml version="1.0"?>

<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">

    <xs:element name="student">
        <xs:complexType>
            <xs:sequence>

                <xs:element name="name" type="xs:string"/>
                <xs:element name="roll" type="xs:integer"/>
                <xs:element name="age" type="xs:integer"/>

            </xs:sequence>
        </xs:complexType>
    </xs:element>

</xs:schema>
```

**Step 2: Connect XSD with XML**

```
<student xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="student.xsd">

    <name>Rahul</name>
    <roll>101</roll>
    <age>21</age>

</student>
```

Now an XSD-aware validator can check the document.

### **Important XSD data types**

|Data type|Purpose|
|---|---|
|`xs:string`|Text|
|`xs:integer`|Whole numbers|
|`xs:decimal`|Decimal numbers|
|`xs:boolean`|True or false|
|`xs:date`|Date|
|`xs:time`|Time|

### **Simple Type vs Complex Type**

- **Simple Type:** Contains only text values and no child elements or attributes.
    
- **Complex Type:** Can contain child elements, attributes, or mixed content.
    

For example:

```
<age>21</age>
```

This can use a simple type.

```
<student>
    <name>Rahul</name>
    <age>21</age>
</student>
```

This requires a complex type for the `student` element.

### **DTD vs XML Schema**

Very important exam question

|DTD|XML Schema (XSD)|
|---|---|
|Uses non-XML syntax|Uses XML syntax|
|Limited data types|Supports many data types|
|Limited validation|Advanced validation|
|Limited namespace support|Supports namespaces|
|Less powerful|More powerful|
|Easier to write|More detailed to write|

**Exam conclusion:** XML Schema is generally preferred over DTD because it provides better data type support, namespace support, and validation capabilities.

## **4. XML Object Models**

### **What is an XML Object Model?**

An XML Object Model represents an XML document in a structured form that a computer program can access and manipulate.

In simple language:

An XML document contains elements, attributes, and text. An object model represents these components as objects or nodes.

The most common example is the **Document Object Model (DOM)**.

### **Example XML**

```
<student>
    <name>Rahul</name>
    <roll>101</roll>
</student>
```

Its tree representation looks like this:

**Document**

**student**

**name**

Rahul

**roll**

101

Simple tree representation of an XML document

### **Important nodes in DOM**

1. Document Node: Represents the complete XML document.
    
2. Element Node: Represents XML tags.
    
3. Attribute Node: Represents attributes of elements.
    
4. Text Node: Represents the text inside elements.
    

### **Why do we need object models?**

They allow programs to:

- Read XML data.
    
- Access specific elements.
    
- Modify existing elements.
    
- Add or delete elements.
    
- Navigate through document structures.
    

For example, a program can access the student's name without manually reading the entire XML file as plain text.

## **5. Presenting and Using XML**

XML stores data, but it does not define how that data should look on the screen.

To present XML data, we commonly use CSS and XSLT.

### **A. Presenting XML using CSS**

CSS can control the appearance of XML elements.

Example XML:

```
<?xml-stylesheet type="text/css" href="style.css"?>

<student>
    <name>Rahul</name>
    <branch>CSE</branch>
</student>
```

CSS (`style.css`):

```
student {
    display: block;
    background: lightblue;
    padding: 15px;
}

name {
    display: block;
    color: blue;
    font-size: 24px;
}

branch {
    display: block;
    color: green;
}
```

CSS changes the visual appearance of XML elements.

### **B. Presenting XML using XSLT**

**XSLT (Extensible Stylesheet Language Transformations)** transforms XML documents into other formats, such as HTML, XML, or text.

Example:

XML data:

```
<student>
    <name>Rahul</name>
</student>
```

XSLT can transform this into HTML:

```
<h2>Student Details</h2>
<p>Rahul</p>
```

### **CSS vs XSLT**

|CSS|XSLT|
|---|---|
|Controls presentation|Transforms XML data|
|Changes visual appearance|Can change document structure|
|Cannot rearrange data in general|Can rearrange and filter data|
|Used mainly for styling|Used for transformation|

### **Applications of XML**

1. Data exchange between applications.
    
2. Configuration files.
    
3. Web services and APIs (for example, SOAP).
    
4. Storing structured information.
    
5. Document formats such as SVG.
    

## **6. XML Processors: DOM and SAX**

An **XML Processor** is software that reads and processes XML documents.

Two commonly used XML processing techniques are:

1. DOM (Document Object Model)
    
2. SAX (Simple API for XML)
    

Both are used to read XML documents, but they work differently.

### **A. DOM Parser**

DOM stands for **Document Object Model**.

It reads the entire XML document and creates a tree structure in memory.

After creating the tree, a program can access, modify, add, or delete elements.

**Working of DOM:**

**XML Document**

**DOM Parser**

Reads the complete document

**Tree Structure in Memory**

Elements, attributes and text nodes

**Access / Modify / Delete Data**

**Example using JavaScript:**

```
let xml = `
<student>
    <name>Rahul</name>
    <roll>101</roll>
</student>`;

let parser = new DOMParser();

let doc = parser.parseFromString(
    xml, "text/xml"
);

let name = doc.getElementsByTagName("name")[0];

console.log(name.textContent);
```

Output:

```
Rahul
```

**Advantages:**

- Easy to navigate XML documents.
    
- Allows modification of XML data.
    
- Supports random access to elements.
    

**Disadvantages:**

- Requires more memory.
    
- Not ideal for very large XML files.
    

### **B. SAX Parser**

SAX stands for **Simple API for XML**.

It is an event-based XML parser that reads an XML document sequentially.

Unlike DOM, it does not load the entire document into memory.

It generates events whenever it encounters something such as:

- Start of an element.
    
- End of an element.
    
- Text content.
    

**Working of SAX:**

**XML Document**

**SAX Parser**

Reads sequentially

**Start Tag**

**Text**

**End Tag**

**Event Handlers**

Perform actions when events occur

**Example of SAX events:**

For this XML:

```
<student>
    <name>Rahul</name>
</student>
```

The SAX parser generates events in sequence:

```
Start Element: student
Start Element: name
Characters: Rahul
End Element: name
End Element: student
```

The application processes these events using event handlers.

**Advantages:**

- Requires less memory.
    
- Suitable for large XML files.
    
- Processes data sequentially.
    

**Disadvantages:**

- Cannot directly access previously processed elements.
    
- Does not provide a complete tree structure.
    
- Modifying XML is more difficult.
    

### **DOM vs SAX**

Important 5-mark question

|DOM|SAX|
|---|---|
|Tree-based parser|Event-based parser|
|Loads entire document into memory|Reads sequentially|
|Requires more memory|Requires less memory|
|Supports random access|Sequential access|
|Allows easy modification|Not designed for direct modification|
|Generally suitable for smaller documents|Suitable for large documents|
|Easier navigation|Requires event handlers|

**Remember this simple difference:**

- DOM = Read everything, create a tree, then access data.
    
- SAX = Read step by step, generate events, process immediately.
    

# **7. Quick Revision Sheet**

These are the concepts you should be able to recall before your examination.

|Topic|One-line definition|
|---|---|
|XML|Language used to store and exchange structured data|
|DTD|Defines the legal structure of an XML document|
|XSD|Defines XML structure, data types and validation rules|
|XML Object Model|Represents XML data as accessible objects/nodes|
|CSS|Used to style XML elements|
|XSLT|Used to transform XML documents|
|DOM|Tree-based XML processing model|
|SAX|Event-based XML processing model|

## **Practical mini-experiment**

Let's connect the concepts instead of treating them as eight unrelated definitions.

Create a folder named `xml-practice` and create these files:

```
xml-practice/
│
├── student.xml
├── student.dtd
├── student.xsd
└── style.css
```

Try these tasks:

- Create an XML document containing student details.
    
- Define its structure using DTD.
    
- Define its data types using XSD.
    
- Apply CSS styling to the XML document.
    
- Open the XML file in a browser and observe its structure.
    
- Understand how DOM accesses the student's name.
    
- Trace the sequence of SAX events manually.
    

You don't need to install a special XML editor. VS Code or even a basic text editor is enough.

## **8. Test Your Understanding**

Let's check whether you've understood the fundamentals. Answer these without looking at the notes.

**XML knowledge check**

0/4 answered

**1****.** **Which technology defines the structure and data types of an XML document?**

CSS

DTD

XSD

SAX

**2****.** **Which XML parser creates a complete tree structure in memory?**

SAX

DOM

DTD

XSLT

**3****.** **Which parser is more suitable for processing very large XML files?**

DOM

SAX

CSS

DTD

**4****.** **What does #PCDATA represent in DTD?**

Integer data

Parsed character data

XML attributes

Root element

Check answers

**My recommendation:** Learn the differences between DTD vs XSD and DOM vs SAX particularly well. These are natural comparison questions in university examinations. Also practise writing one small XML document with its DTD and XSD. That covers the practical foundation without wasting hours memorising syntax nobody expects you to type from memory perfectly.
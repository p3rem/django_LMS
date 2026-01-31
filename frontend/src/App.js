import { useState, useEffect } from 'react';
import './App.css';
import React from 'react';
import axios from 'axios';

function App() {
  const [students, setStudents] = useState([]);
  const [aboutus, setAboutus] = useState([]);
  const [collegecontact, setCollegecontact] = useState([]);
  const [contactus, setContactus] = useState([]);
  const [activeTab, setActiveTab] = useState('students');
  
  const [studentForm, setStudentForm] = useState({
    name: '',
    age: '',
    email: '',
    dept: ''
  });

  const [aboutusForm, setAboutusForm] = useState({
    college_name: '',
    location: '',
    established_year: '',
    mission: '',
    vision: ''
  });

  const [collegecontactForm, setCollegecontactForm] = useState({
    phone: '',
    email: '',
    address: '',
    city: '',
    state: '',
    pincode: ''
  });

  const [contactusForm, setContactusForm] = useState({
    name: '',
    email: '',
    message: ''
  });

  useEffect(() => {
    
    fetch('http://localhost:8000/react/')
      .then(response => response.json())
      .then(data => {
        setStudents(data.students || []);
        setAboutus(data.aboutus || []);
        setCollegecontact(data.collegecontact || []);
        setContactus(data.contactus || []);
      })
      .catch(error => console.error('Error fetching data:', error));
  }, []);

  const handleStudentInputChange = (e) => {
    const { name, value } = e.target;
    setStudentForm(prevState => ({
      ...prevState,
      [name]: value
    }));
  };

  const handleAboutusInputChange = (e) => {
    const { name, value } = e.target;
    setAboutusForm(prevState => ({
      ...prevState,
      [name]: value
    }));
  };

  const handleCollegecontactInputChange = (e) => {
    const { name, value } = e.target;
    setCollegecontactForm(prevState => ({
      ...prevState,
      [name]: value
    }));
  };

  const handleContactusInputChange = (e) => {
    const { name, value } = e.target;
    setContactusForm(prevState => ({
      ...prevState,
      [name]: value
    }));
  };

  const handleStudentSubmit = (e) => {
    e.preventDefault();
    fetch('http://localhost:8000/react/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(studentForm)
    })
      .then(response => response.json())
      .then(data => {
        setStudents([...students, studentForm]);
        setStudentForm({
          name: '',
          age: '',
          email: '',
          dept: ''
        });
        alert('Student added successfully!');
      })
      .catch(error => {
        console.error('Error adding student:', error);
        alert('Error adding student. Please check the console for details.');
      });
  };

  const handleAboutusSubmit = (e) => {
    e.preventDefault();
    fetch('http://localhost:8000/college/aboutus/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(aboutusForm)
    })
      .then(response => response.json())
      .then(data => {
        setAboutus([...aboutus, aboutusForm]);
        setAboutusForm({
          college_name: '',
          location: '',
          established_year: '',
          mission: '',
          vision: ''
        });
        alert('About Us added successfully!');
      })
      .catch(error => {
        console.error('Error adding about us:', error);
        alert('Error adding about us. Please check the console for details.');
      });
  };

  const handleCollegecontactSubmit = (e) => {
    e.preventDefault();
    fetch('http://localhost:8000/college/contact/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(collegecontactForm)
    })
      .then(response => response.json())
      .then(data => {
        setCollegecontact([...collegecontact, collegecontactForm]);
        setCollegecontactForm({
          phone: '',
          email: '',
          address: '',
          city: '',
          state: '',
          pincode: ''
        });
        alert('College contact added successfully!');
      })
      .catch(error => {
        console.error('Error adding college contact:', error);
        alert('Error adding college contact. Please check the console for details.');
      });
  };

  const handleContactusSubmit = (e) => {
    e.preventDefault();
    fetch('http://localhost:8000/college/contactus/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(contactusForm)
    })
      .then(response => response.json())
      .then(data => {
        setContactus([...contactus, contactusForm]);
        setContactusForm({
          name: '',
          email: '',
          message: ''
        });
        alert('Contact us message added successfully!');
      })
      .catch(error => {
        console.error('Error adding contact us:', error);
        alert('Error adding contact us. Please check the console for details.');
      });
  };

  const handleDelete = (modelType, id) => {
    if (window.confirm('Are you sure you want to delete this item?')) {
      fetch('http://localhost:8000/react/', {
        method: 'DELETE',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ model: modelType, id: id })
      })
        .then(response => response.json())
        .then(data => {
          if (data.success) {
            // Update the appropriate state
            if (modelType === 'student') {
              setStudents(students.filter(item => item.id !== id));
            } else if (modelType === 'aboutus') {
              setAboutus(aboutus.filter(item => item.id !== id));
            } else if (modelType === 'collegecontact') {
              setCollegecontact(collegecontact.filter(item => item.id !== id));
            } else if (modelType === 'contactus') {
              setContactus(contactus.filter(item => item.id !== id));
            }
            alert('Item deleted successfully!');
          } else {
            alert('Error deleting item: ' + data.error);
          }
        })
        .catch(error => {
          console.error('Error deleting item:', error);
          alert('Error deleting item. Please check the console for details.');
        });
    }
  };

  return (
    <>
      <nav>
        <ul>
          <li><button onClick={() => setActiveTab('students')}>Students</button></li>
          <li><button onClick={() => setActiveTab('aboutus')}>About Us</button></li>
          <li><button onClick={() => setActiveTab('collegecontact')}>College Contact</button></li>
          <li><button onClick={() => setActiveTab('contactus')}>Contact Us</button></li>
        </ul>
      </nav>
      <h1>Welcome to React</h1>
      
      {/* Students Tab */}
      {activeTab === 'students' && (
        <div>
          <div className="form-container">
            <h2>Add New Student</h2>
            <form onSubmit={handleStudentSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="name">Name:</label>
                  <input
                    type="text"
                    id="name"
                    name="name"
                    value={studentForm.name}
                    onChange={handleStudentInputChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="age">Age:</label>
                  <input
                    type="number"
                    id="age"
                    name="age"
                    value={studentForm.age}
                    onChange={handleStudentInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="email">Email:</label>
                  <input
                    type="email"
                    id="email"
                    name="email"
                    value={studentForm.email}
                    onChange={handleStudentInputChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="dept">Department:</label>
                  <input
                    type="text"
                    id="dept"
                    name="dept"
                    value={studentForm.dept}
                    onChange={handleStudentInputChange}
                  />
                </div>
              </div>

              <button type="submit" className="submit-btn">Add Student</button>
            </form>
          </div>

          <h2>Student List</h2>
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Email</th>
                <th>Age</th>
                <th>Department</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {students.map((student, index) => (
                <tr key={index}>
                  <td>{student.name}</td>
                  <td>{student.email}</td>
                  <td>{student.age}</td>
                  <td>{student.dept || 'N/A'}</td>
                  <td>
                    <button onClick={() => handleDelete('student', student.id)}>Delete</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* About Us Tab */}
      {activeTab === 'aboutus' && (
        <div>
          <div className="form-container">
            <h2>Add About Us Information</h2>
            <form onSubmit={handleAboutusSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="college_name">College Name:</label>
                  <input
                    type="text"
                    id="college_name"
                    name="college_name"
                    value={aboutusForm.college_name}
                    onChange={handleAboutusInputChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="location">Location:</label>
                  <input
                    type="text"
                    id="location"
                    name="location"
                    value={aboutusForm.location}
                    onChange={handleAboutusInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="established_year">Established Year:</label>
                  <input
                    type="number"
                    id="established_year"
                    name="established_year"
                    value={aboutusForm.established_year}
                    onChange={handleAboutusInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="mission">Mission:</label>
                  <textarea
                    id="mission"
                    name="mission"
                    value={aboutusForm.mission}
                    onChange={handleAboutusInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="vision">Vision:</label>
                  <textarea
                    id="vision"
                    name="vision"
                    value={aboutusForm.vision}
                    onChange={handleAboutusInputChange}
                    required
                  />
                </div>
              </div>

              <button type="submit" className="submit-btn">Add About Us</button>
            </form>
          </div>

          <h2>About Us</h2>
          <table>
            <thead>
              <tr>
                <th>College Name</th>
                <th>Location</th>
                <th>Established Year</th>
                <th>Mission</th>
                <th>Vision</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {aboutus.map((item, index) => (
                <tr key={index}>
                  <td>{item.college_name}</td>
                  <td>{item.location}</td>
                  <td>{item.established_year}</td>
                  <td>{item.mission}</td>
                  <td>{item.vision}</td>
                  <td>
                    <button onClick={() => handleDelete('aboutus', item.id)}>Delete</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* College Contact Tab */}
      {activeTab === 'collegecontact' && (
        <div>
          <div className="form-container">
            <h2>Add College Contact Information</h2>
            <form onSubmit={handleCollegecontactSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="phone">Phone:</label>
                  <input
                    type="text"
                    id="phone"
                    name="phone"
                    value={collegecontactForm.phone}
                    onChange={handleCollegecontactInputChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="email">Email:</label>
                  <input
                    type="email"
                    id="email"
                    name="email"
                    value={collegecontactForm.email}
                    onChange={handleCollegecontactInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="address">Address:</label>
                  <input
                    type="text"
                    id="address"
                    name="address"
                    value={collegecontactForm.address}
                    onChange={handleCollegecontactInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="city">City:</label>
                  <input
                    type="text"
                    id="city"
                    name="city"
                    value={collegecontactForm.city}
                    onChange={handleCollegecontactInputChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="state">State:</label>
                  <input
                    type="text"
                    id="state"
                    name="state"
                    value={collegecontactForm.state}
                    onChange={handleCollegecontactInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="pincode">Pincode:</label>
                  <input
                    type="text"
                    id="pincode"
                    name="pincode"
                    value={collegecontactForm.pincode}
                    onChange={handleCollegecontactInputChange}
                    required
                  />
                </div>
              </div>

              <button type="submit" className="submit-btn">Add College Contact</button>
            </form>
          </div>

          <h2>College Contact</h2>
          <table>
            <thead>
              <tr>
                <th>Phone</th>
                <th>Email</th>
                <th>Address</th>
                <th>City</th>
                <th>State</th>
                <th>Pincode</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {collegecontact.map((item, index) => (
                <tr key={index}>
                  <td>{item.phone}</td>
                  <td>{item.email}</td>
                  <td>{item.address}</td>
                  <td>{item.city}</td>
                  <td>{item.state}</td>
                  <td>{item.pincode}</td>
                  <td>
                    <button onClick={() => handleDelete('collegecontact', item.id)}>Delete</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* Contact Us Tab */}
      {activeTab === 'contactus' && (
        <div>
          <div className="form-container">
            <h2>Add Contact Us Message</h2>
            <form onSubmit={handleContactusSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="name">Name:</label>
                  <input
                    type="text"
                    id="name"
                    name="name"
                    value={contactusForm.name}
                    onChange={handleContactusInputChange}
                    required
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="email">Email:</label>
                  <input
                    type="email"
                    id="email"
                    name="email"
                    value={contactusForm.email}
                    onChange={handleContactusInputChange}
                    required
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="message">Message:</label>
                  <textarea
                    id="message"
                    name="message"
                    value={contactusForm.message}
                    onChange={handleContactusInputChange}
                    required
                  />
                </div>
              </div>

              <button type="submit" className="submit-btn">Submit Message</button>
            </form>
          </div>

          <h2>Contact Us Messages</h2>
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Email</th>
                <th>Message</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {contactus.map((item, index) => (
                <tr key={index}>
                  <td>{item.name}</td>
                  <td>{item.email}</td>
                  <td>{item.message}</td>
                  <td>
                    <button onClick={() => handleDelete('contactus', item.id)}>Delete</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  );
}

export default App;

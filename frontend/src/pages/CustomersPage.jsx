import { useState, useEffect } from 'react';
import { customerApi } from '../services/api';
import CustomerList from '../components/CustomerList';
import CustomerForm from '../components/CustomerForm';
import { FiPlus } from 'react-icons/fi';

export default function CustomersPage() {
  const [customers, setCustomers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [isFormOpen, setIsFormOpen] = useState(false);
  const [editingCustomer, setEditingCustomer] = useState(null);
  const [notification, setNotification] = useState({ show: false, message: '', type: '' });

  useEffect(() => {
    loadCustomers();
  }, []);

  const loadCustomers = async () => {
    try {
      setLoading(true);
      const response = await customerApi.getAll();
      setCustomers(response.data);
    } catch (error) {
      showNotification(error.message || 'Failed to load customers', 'error');
    } finally {
      setLoading(false);
    }
  };

  const showNotification = (message, type = 'success') => {
    setNotification({ show: true, message, type });
    setTimeout(() => {
      setNotification({ show: false, message: '', type: '' });
    }, 3000);
  };

  const handleCreate = () => {
    setEditingCustomer(null);
    setIsFormOpen(true);
  };

  const handleEdit = (customer) => {
    setEditingCustomer(customer);
    setIsFormOpen(true);
  };

  const handleFormSubmit = async (data) => {
    try {
      if (editingCustomer) {
        await customerApi.update(editingCustomer.id, data);
        showNotification('Customer updated successfully', 'success');
      } else {
        await customerApi.create(data);
        showNotification('Customer created successfully', 'success');
      }
      setIsFormOpen(false);
      setEditingCustomer(null);
      loadCustomers();
    } catch (error) {
      throw error;
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this customer?')) {
      try {
        await customerApi.delete(id);
        showNotification('Customer deleted successfully', 'success');
        loadCustomers();
      } catch (error) {
        showNotification(error.message || 'Failed to delete customer', 'error');
      }
    }
  };

  return (
    <div>
      {/* Header */}
      <div className="mb-6 flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-900">Customers</h1>
        <button
          onClick={handleCreate}
          className="inline-flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors shadow-md"
        >
          <FiPlus className="mr-2" />
          Add Customer
        </button>
      </div>

      {/* Customer List */}
      <CustomerList
        customers={customers}
        onEdit={handleEdit}
        onDelete={handleDelete}
        loading={loading}
      />

      {/* Form Modal */}
      <CustomerForm
        customer={editingCustomer}
        isOpen={isFormOpen}
        onClose={() => {
          setIsFormOpen(false);
          setEditingCustomer(null);
        }}
        onSubmit={handleFormSubmit}
      />

      {/* Notification Toast */}
      {notification.show && (
        <div
          className={`fixed bottom-4 right-4 px-6 py-3 rounded-lg shadow-lg z-50 ${
            notification.type === 'error' ? 'bg-red-600' : 'bg-green-600'
          } text-white`}
        >
          {notification.message}
        </div>
      )}
    </div>
  );
}

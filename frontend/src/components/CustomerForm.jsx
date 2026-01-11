import { useState, useEffect } from 'react';
import { Formik, Form, Field, ErrorMessage } from 'formik';
import * as Yup from 'yup';
import DatePicker from 'react-datepicker';
import 'react-datepicker/dist/react-datepicker.css';
import { FiX } from 'react-icons/fi';

const customerSchema = Yup.object().shape({
  name: Yup.string().required('Name is required').min(1, 'Name must be at least 1 character'),
  account_id: Yup.string().required('Account ID is required').min(1, 'Account ID must be at least 1 character'),
  meter_id: Yup.string(),
  agreement_start_date: Yup.date().nullable(),
  agreement_end_date: Yup.date()
    .nullable()
    .when('agreement_start_date', {
      is: (date) => date !== null,
      then: (schema) => schema.min(Yup.ref('agreement_start_date'), 'End date must be after start date'),
    }),
  agreement_id: Yup.string(),
  address: Yup.string(),
});

export default function CustomerForm({ customer, isOpen, onClose, onSubmit }) {
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!isOpen) return null;

  const initialValues = customer
    ? {
        name: customer.name || '',
        account_id: customer.account_id || '',
        meter_id: customer.meter_id || '',
        agreement_start_date: customer.agreement_start_date ? new Date(customer.agreement_start_date) : null,
        agreement_end_date: customer.agreement_end_date ? new Date(customer.agreement_end_date) : null,
        agreement_id: customer.agreement_id || '',
        address: customer.address || '',
      }
    : {
        name: '',
        account_id: '',
        meter_id: '',
        agreement_start_date: null,
        agreement_end_date: null,
        agreement_id: '',
        address: '',
      };

  const handleSubmit = async (values, { setFieldError }) => {
    setIsSubmitting(true);
    try {
      const formattedValues = {
        ...values,
        agreement_start_date: values.agreement_start_date ? values.agreement_start_date.toISOString().split('T')[0] : null,
        agreement_end_date: values.agreement_end_date ? values.agreement_end_date.toISOString().split('T')[0] : null,
      };
      await onSubmit(formattedValues);
      onClose();
    } catch (error) {
      if (error.message.includes('account_id')) {
        setFieldError('account_id', error.message);
      } else {
        setFieldError('name', error.message);
      }
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div className="flex justify-between items-center p-6 border-b">
          <h2 className="text-2xl font-bold text-gray-900">
            {customer ? 'Edit Customer' : 'Add Customer'}
          </h2>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600 transition-colors"
          >
            <FiX size={24} />
          </button>
        </div>

        <Formik
          initialValues={initialValues}
          validationSchema={customerSchema}
          onSubmit={handleSubmit}
        >
          {({ setFieldValue, values, errors, touched }) => (
            <Form className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {/* Name */}
                <div className="md:col-span-2">
                  <label htmlFor="name" className="block text-sm font-medium text-gray-700 mb-1">
                    Name <span className="text-red-600">*</span>
                  </label>
                  <Field
                    name="name"
                    type="text"
                    className={`w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 ${
                      errors.name && touched.name
                        ? 'border-red-600 focus:ring-red-600'
                        : 'border-gray-300 focus:ring-blue-600'
                    }`}
                  />
                  <ErrorMessage name="name" component="div" className="text-red-600 text-sm mt-1" />
                </div>

                {/* Account ID */}
                <div className="md:col-span-2">
                  <label htmlFor="account_id" className="block text-sm font-medium text-gray-700 mb-1">
                    Account ID <span className="text-red-600">*</span>
                  </label>
                  <Field
                    name="account_id"
                    type="text"
                    className={`w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 ${
                      errors.account_id && touched.account_id
                        ? 'border-red-600 focus:ring-red-600'
                        : 'border-gray-300 focus:ring-blue-600'
                    }`}
                  />
                  <ErrorMessage name="account_id" component="div" className="text-red-600 text-sm mt-1" />
                </div>

                {/* Meter ID */}
                <div>
                  <label htmlFor="meter_id" className="block text-sm font-medium text-gray-700 mb-1">
                    Meter ID
                  </label>
                  <Field
                    name="meter_id"
                    type="text"
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
                  />
                  <ErrorMessage name="meter_id" component="div" className="text-red-600 text-sm mt-1" />
                </div>

                {/* Agreement ID */}
                <div>
                  <label htmlFor="agreement_id" className="block text-sm font-medium text-gray-700 mb-1">
                    Agreement ID
                  </label>
                  <Field
                    name="agreement_id"
                    type="text"
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
                  />
                  <ErrorMessage name="agreement_id" component="div" className="text-red-600 text-sm mt-1" />
                </div>

                {/* Agreement Start Date */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Agreement Start Date
                  </label>
                  <DatePicker
                    selected={values.agreement_start_date}
                    onChange={(date) => setFieldValue('agreement_start_date', date)}
                    className={`w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 ${
                      errors.agreement_start_date && touched.agreement_start_date
                        ? 'border-red-600 focus:ring-red-600'
                        : 'border-gray-300 focus:ring-blue-600'
                    }`}
                    dateFormat="yyyy-MM-dd"
                  />
                  <ErrorMessage name="agreement_start_date" component="div" className="text-red-600 text-sm mt-1" />
                </div>

                {/* Agreement End Date */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Agreement End Date
                  </label>
                  <DatePicker
                    selected={values.agreement_end_date}
                    onChange={(date) => setFieldValue('agreement_end_date', date)}
                    minDate={values.agreement_start_date}
                    className={`w-full px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 ${
                      errors.agreement_end_date && touched.agreement_end_date
                        ? 'border-red-600 focus:ring-red-600'
                        : 'border-gray-300 focus:ring-blue-600'
                    }`}
                    dateFormat="yyyy-MM-dd"
                  />
                  <ErrorMessage name="agreement_end_date" component="div" className="text-red-600 text-sm mt-1" />
                </div>

                {/* Address */}
                <div className="md:col-span-2">
                  <label htmlFor="address" className="block text-sm font-medium text-gray-700 mb-1">
                    Address
                  </label>
                  <Field
                    name="address"
                    as="textarea"
                    rows="3"
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600"
                  />
                  <ErrorMessage name="address" component="div" className="text-red-600 text-sm mt-1" />
                </div>
              </div>

              <div className="flex justify-end space-x-4 mt-6 pt-6 border-t">
                <button
                  type="button"
                  onClick={onClose}
                  className="px-6 py-2 text-gray-700 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 transition-colors"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={isSubmitting}
                  className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {isSubmitting ? 'Saving...' : customer ? 'Update' : 'Create'}
                </button>
              </div>
            </Form>
          )}
        </Formik>
      </div>
    </div>
  );
}
